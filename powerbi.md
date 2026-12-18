# Delivery reliability in Power BI

Create a blank query named delivery in Power BI Desktop. Paste the following into Advanced Editor, then choose Close & Apply.

```powerquery
let
    Source = Csv.Document(Web.Contents("https://karishmagurnanii.github.io/computational-physics/delivery.csv"),[Delimiter=",", Encoding=65001]),
    Headers = Table.PromoteHeaders(Source),
    Types = Table.TransformColumnTypes(Headers,{ {"month", type text},{"state",type text},{"late", type logical},{"n", Int64.Type},{"rated",Int64.Type},{"poor",Int64.Type} }),
    Calendar = Table.AddColumn(Types,"MonthStart",each Date.FromText([month] & "-01",[Format="yyyy-MM-dd"]),type date)
in
    Calendar
```

Create each measure separately. Use percentages with one decimal place for the last three measures.

```dax
Orders = SUM(delivery[n])
Late Orders = CALCULATE([Orders], delivery[late] = TRUE())
Late Rate = DIVIDE([Late Orders], [Orders])
Review Coverage = DIVIDE(SUM(delivery[rated]), [Orders])
Low Rating Share = DIVIDE(SUM(delivery[poor]), SUM(delivery[rated]))
```

Place MonthStart and state slicers above the four headline cards. Compare Low Rating Share by late status and rank states by Late Orders. Disable the state slicer interaction on the ranking to preserve context. Check the unfiltered totals against 96,470 deliveries and 6,534 late orders. Each row represents a state, month and delivery status. Counting rows would understate volume.
