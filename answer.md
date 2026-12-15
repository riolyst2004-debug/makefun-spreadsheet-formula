The overdue-invoice list that rebuilds itself
Formula:
Put in H2: =IFERROR(SORT(FILTER(A2:F1000,(F2:F1000="Unpaid")*(E2:E1000<TODAY())),5,TRUE),"Nothing overdue")
Columns: A invoice no, B customer, C phone, D amount, E due date, F status.
Works in:
Microsoft Excel 365 and Excel 2021+ (FILTER, SORT, IFERROR).
Example:
Rows: INV-01, Ana, 0812, 500000, 2026-12-10, Unpaid / INV-02, Budi, 0813, 250000, 2026-12-20, Paid / INV-03, Citra, 0814, 750000, 2026-12-12, Unpaid. On 2026-12-15, H2 spills INV-01 and INV-03 only, oldest due date first, ready to chase.
Why it saves an hour:
Staff normally filter, copy, paste, and sort overdue invoices by hand every morning, then redo it after every payment. This one cell rebuilds the chase list instantly whenever a status flips to Paid or a due date passes, so the daily copy-paste-sort routine disappears.
When not to use it:
Older Excel (2019 and earlier) and Google Sheets with different locale separators will show #NAME? or parse errors; also keep H2's spill area empty or you get #SPILL!.
