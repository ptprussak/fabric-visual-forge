# Native Power BI SVG readiness board — DAX starter

Independent adaptation, 2026-12-09. Import `PowerBI_UX_Dec09_Tasks.csv` as `Tasks`. Convert TaskID, X, Y, DueDay, DoneDay to whole numbers; keep empty DoneDay as BLANK. TaskID unique, positions fixed, labels are trusted static ASCII from the provided CSV. This sample models December 2026 days as integers, not general dates. Use proper Date columns in real models.

Create two disconnected calculated tables; do not relate them to Tasks. Configure both slicers as single-select, no Select All. Choose Snapshot initially.

```dax
Mode = DATATABLE("Mode", STRING, {{"Snapshot"}, {"Replay"}})
ReplayDay = GENERATESERIES(1, 9, 1)
```

Create measures individually (not a single pasted multi-measure script).

```dax
As Of Day =
VAR M = SELECTEDVALUE('Mode'[Mode])
RETURN SWITCH(M, "Snapshot", 9, "Replay", SELECTEDVALUE(ReplayDay[Value]), BLANK())
```

Snapshot is the fixed synthetic evidence cut, not the clock. In production use a certified data timestamp and an approved business timezone; permit replay only across known valid history.

```dax
Task Count = COUNTROWS(Tasks) + 0
Due Count =
VAR D = [As Of Day]
RETURN IF(NOT ISBLANK(D), COUNTROWS(FILTER(Tasks, Tasks[DueDay] <= D)) + 0)
Done Count =
VAR D = [As Of Day]
RETURN IF(NOT ISBLANK(D), COUNTROWS(FILTER(Tasks, NOT ISBLANK(Tasks[DoneDay]) && Tasks[DoneDay] <= D)) + 0)
Overdue Count =
VAR D = [As Of Day]
RETURN IF(NOT ISBLANK(D), COUNTROWS(FILTER(Tasks, Tasks[DueDay] <= D && (ISBLANK(Tasks[DoneDay]) || Tasks[DoneDay] > D))) + 0)
Task State =
VAR D = [As Of Day]
VAR Done = SELECTEDVALUE(Tasks[DoneDay])
VAR Due = SELECTEDVALUE(Tasks[DueDay])
RETURN IF(NOT HASONEVALUE(Tasks[TaskID]) || ISBLANK(D) || ISBLANK(Due), BLANK(),
    SWITCH(TRUE(), NOT ISBLANK(Done) && Done <= D, "Complete", Due <= D, "Overdue", "Not due"))
Task Done As Of =
VAR D = [As Of Day]
VAR Done = SELECTEDVALUE(Tasks[DoneDay])
RETURN IF(HASONEVALUE(Tasks[TaskID]) && NOT ISBLANK(D) && NOT ISBLANK(Done) && Done <= D, Done)
```

Overdue is defined at end of the selected day, including tasks due that day. For live intra-day tracking change the comparison to a timestamp/deadline policy.

```dax
Readiness SVG =
VAR D = [As Of Day]
VAR Marks =
    CONCATENATEX(
        Tasks,
        VAR Done = Tasks[DoneDay]
        VAR Due = Tasks[DueDay]
        VAR State = SWITCH(TRUE(), NOT ISBLANK(Done) && Done <= D, "C", Due <= D, "O", "N")
        VAR FillColor = SWITCH(State, "C", "#147c79", "O", "#b34f31", "#71828f")
        VAR X = Tasks[X]
        VAR Y = Tasks[Y]
        RETURN "<g><rect x='" & FORMAT(X-14,"0","en-US") & "' y='" & FORMAT(Y,"0","en-US") & "' width='118' height='48' rx='6' fill='" & FillColor & "'/>"
          & "<text x='" & FORMAT(X+45,"0","en-US") & "' y='" & FORMAT(Y+19,"0","en-US") & "' text-anchor='middle' fill='white' font-size='13'>" & Tasks[ShortLabel] & "</text>"
          & "<text x='" & FORMAT(X+45,"0","en-US") & "' y='" & FORMAT(Y+35,"0","en-US") & "' text-anchor='middle' fill='white' font-size='10'>" & State & " - due " & FORMAT(Due,"0","en-US") & "</text></g>",
        "", Tasks[TaskID], ASC)
VAR Backdrop = "<g fill='#e9f0f2'><rect x='9' y='10' width='142' height='230' rx='8'/><rect x='159' y='10' width='142' height='230' rx='8'/><rect x='309' y='10' width='142' height='230' rx='8'/><rect x='459' y='10' width='142' height='230' rx='8'/></g><g fill='#264654' text-anchor='middle' font-size='13'><text x='80' y='30'>Ingest</text><text x='230' y='30'>Transform</text><text x='380' y='30'>Model</text><text x='530' y='30'>Release</text></g>"
VAR Raw = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 610 252' font-family='sans-serif'>" & Backdrop & Marks & "</svg>"
RETURN IF(ISBLANK(D) || [Task Count] = 0, BLANK(), "data:image/svg+xml;utf8," & SUBSTITUTE(SUBSTITUTE(Raw,"%","%25"),"#","%23"))
```

Set Readiness SVG measure data category to Image URL. Add native Image visual > Style > Image source > Select from data, bind measure and Fit. Add three native cards (Due Count, Done Count, Overdue Count), separate Task Count, native detail table with TaskID, Stage, ShortLabel, DueDay, Task Done As Of, Task State. Hide raw DoneDay from the historical table (not a security control). Use a title with as-of date and legend C / O / N. Add alt text and verify keyboard/touch access to details. If labels are dynamic, XML escape user-controlled text and properly URI-encode; the above is only for the trusted sample. The static stage names contain no sensitive data; in production avoid exposing restricted names or geometry if those are sensitive. Do not remove RLS filters to fill missing nodes. SVG is an image, not individually selectable marks. A native Matrix is the production fallback.

## Holiday starter
Use an unrelated DayChoice = GENERATESERIES(1,25,1) and HolidayMode = DATATABLE("Mode",STRING,{{"Real time"},{"Preview"}}). The clock here represents calendar progress only. In the actual deployment test clock timezone and rollover.

```dax
Holiday Day =
VAR M = SELECTEDVALUE(HolidayMode[Mode])
VAR T = TODAY()
VAR Start = DATE(2026,12,1)
RETURN SWITCH(M,"Real time",MAX(0,MIN(25,DATEDIFF(Start,T,DAY)+1)),"Preview",SELECTEDVALUE(DayChoice[Value]),BLANK())
Holiday Days Left =
VAR M = SELECTEDVALUE(HolidayMode[Mode])
VAR D = [Holiday Day]
RETURN SWITCH(M,"Real time",MAX(0,DATEDIFF(TODAY(),DATE(2026,12,25),DAY)),"Preview",IF(NOT ISBLANK(D),25-D),BLANK())
Holiday SVG =
VAR D = [Holiday Day]
VAR Marks = CONCATENATEX(GENERATESERIES(1,25),
    VAR N = [Value]
    VAR R = SWITCH(TRUE(),N<=2,0,N<=5,1,N<=10,2,N<=17,3,4)
    VAR Offset = SWITCH(R,0,0,1,2,2,5,3,10,4,17)
    VAR C = SWITCH(R,0,2,1,3,2,5,3,7,4,8)
    VAR X = 160+((N-Offset-1)-(C-1)/2)*25
    VAR Y = 66+R*41
    VAR Color = IF(N<=D,SWITCH(MOD(N,3),0,"#edba59",1,"#d86b5c",2,"#9ed8cf"),"#a0afa9")
    RETURN "<circle cx='" & FORMAT(X,"0.0","en-US") & "' cy='" & FORMAT(Y,"0","en-US") & "' r='10.4' fill='" & Color & "'/><text x='" & FORMAT(X,"0.0","en-US") & "' y='" & FORMAT(Y+3.4,"0.0","en-US") & "' text-anchor='middle' fill='#19313e' font-size='9'>" & FORMAT(N,"0","en-US") & "</text>","",[Value],ASC)
VAR Raw = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 320 290' font-family='sans-serif'><path d='M160 13 L210 90 H191 L248 155 H219 L291 248 H29 L101 155 H72 L129 90 H110Z' fill='#176456'/><rect x='143' y='248' width='34' height='28' fill='#87583c'/>" & Marks & "</svg>"
RETURN IF(ISBLANK(D),BLANK(),"data:image/svg+xml;utf8," & SUBSTITUTE(SUBSTITUTE(Raw,"%","%25"),"#","%23"))
```

Set Holiday SVG to Image URL. DayChoice applies only in Preview. Before Dec 1 no ornaments are lit; after Dec 25 all lit. Real-time days-left uses date arithmetic rather than the clamped ordinal.
