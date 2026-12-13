# MAX_LAP_HL_MOB

**Work Item ID:** 12345

---

## 1. Variable Details

| Attribute | Value |
|---|---|
| Existing Variable | No |
| New Variable Name | MAX_LAP_HL_MOB |
| Aggregation ID | GR |
| Destination Table | A |
| Impacted Variable List | NA |

## 2. Source Data

**Source Tables:** B, C, D, E

## 3. Business Logic

For each customer (Aggregation ID = GR), take the maximum Months on Book (MOB) across all active LAP and HL accounts from tables B, C, D and E, after applying the filters below. If no eligible account exists, set the value to 0.

## 4. Filters

- `Loan_Status = 'ACTIVE'`
- `Product_Type IN ('LAP','HL')`
- `MOB >= 0`
- `Account_Open_Date <= Reporting_Date`

## 5. SQL Logic

Not specified in the source document.

## 6. Original Solutioning Information

| Field | Original Value |
|---|---|
| existing variable | No |
| new variable name | MAX_LAP_HL_MOB |
| aggregation id | GR |
| destination table | A |
| source tables | Tables B, C, D, E |
| filters | Loan_Status = 'ACTIVE'; Product_Type IN ('LAP','HL'); MOB >= 0; Account_Open_Date <= Reporting_Date |
| impacted variable list | NA |

## 7. Original Document Content

Please provide confirmation on the below understanding.

Derivation logic: For each customer (Aggregation ID = GR), take the maximum Months on Book (MOB) across all active LAP and HL accounts from tables B, C, D and E, after applying the filters below. If no eligible account exists, set the value to 0.

Filters: Loan_Status = 'ACTIVE'; Product_Type IN ('LAP','HL'); MOB >= 0; Account_Open_Date <= Reporting_Date
