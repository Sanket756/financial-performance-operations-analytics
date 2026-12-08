# Excel report and Power Query

The generated workbook contains filter-ready analysis tables, frozen headers and chart-ready data. In Excel Desktop:
1. Select each output sheet's data and press Ctrl+T to create an Excel Table.
2. Insert PivotTables for AR ageing by currency/customer, AP ageing by due month/vendor, and inventory exceptions by plant/material.
3. Use Data → Get Data → From Text/CSV to connect to data/processed/*.csv.
4. In Power Query, set date and numeric types explicitly; trim text keys; preserve currency and company fields.
5. Refresh queries after rerunning the Python pipeline.

## Power Query M example
```powerquery
let
    Source = Csv.Document(File.Contents("data/processed/ar_invoices.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers,{
        {"invoice_date", type date}, {"due_date", type date},
        {"invoice_amount", type number}, {"outstanding", type number}
    })
in
    Types
```
