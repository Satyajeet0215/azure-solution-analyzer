# AVG_CC_UTIL_6M

**Work Item ID:** 4567

---

## 1. Variable Details

| Attribute | Value |
|---|---|
| Existing Variable | Yes |
| New Variable Name | AVG_CC_UTIL_6M |
| Aggregation ID | CU |
| Destination Table | P |
| Impacted Variable List | MAX_CC_UTIL_6M, AVG_CC_UTIL_3M, CC_UTIL_TREND_FLAG |

## 2. Source Data

**Source Tables:** Q, R, S, T, U

## 3. Business Logic

The variable captures the average credit card utilisation of a customer over the last six statement months, computed across all eligible card accounts held by the customer. The detailed steps are given below.

## 4. Filters

- `Account_Status IN ('OPEN','ACTIVE','DELINQUENT')`
- `Product_Category = 'CREDIT_CARD'`
- `Card_Type NOT IN ('CORPORATE','PREPAID')`
- `Credit_Limit > 0`
- `last 6 statement months`
- `Customer_Segment <> 'STAFF'`
- `Data_Quality_Flag = 'VALID'`

## 5. SQL Logic

Not specified in the source document.

## 6. Original Solutioning Information

| Field | Original Value |
|---|---|
| existing variable | Yes |
| new variable name | AVG_CC_UTIL_6M |
| aggregation id | CU |
| destination table | P |
| source tables | Tables Q, R, S, T, U |
| filters | Account_Status IN ('OPEN','ACTIVE','DELINQUENT'); Product_Category = 'CREDIT_CARD'; Card_Type NOT IN ('CORPORATE','PREPAID'); Credit_Limit > 0; last 6 statement months; Customer_Segment <> 'STAFF'; Data_Quality_Flag = 'VALID' |
| impacted variable list | MAX_CC_UTIL_6M, AVG_CC_UTIL_3M, CC_UTIL_TREND_FLAG |

## 7. Original Document Content

Please provide confirmation on the below understanding.

Derivation logic: The variable captures the average credit card utilisation of a customer over the last six statement months, computed across all eligible card accounts held by the customer. The detailed steps are given below.

Identify all eligible credit card accounts from Table Q (account master) after applying the filters listed below. Join Table R (monthly statement balances) on Account_ID and Statement_Month, and use Table T (customer cross-reference) to map every account to its customer using the Aggregation ID CU, so that joint and linked accounts are counted once per customer.

From Table R, pick Closing_Balance and Credit_Limit for each account for each of the last six statement months, counted back from the Reporting_Month. Where Table S (limit revisions) shows a limit change during the window, use the limit that was in force at the statement date.

Compute the account-level monthly utilisation as Closing_Balance divided by Credit_Limit. Cap the value at 1.50 (150%) to limit the effect of over-limit outliers, and floor it at 0 where the balance is negative (credit balance).

Compute the customer-level monthly utilisation by summing Closing_Balance across all eligible cards of the customer and dividing by the sum of Credit_Limit across the same cards. This is a weighted utilisation, not a simple average of card-level ratios.

Use Table U (bureau and risk flags) to exclude accounts marked as written-off or in legal status. Average the customer-level monthly utilisation over the months in the window that have at least one eligible card. A minimum of 3 valid months is required; otherwise the variable is set to NULL.

Round the final output to 4 decimal places and load it into the destination Table P against the Aggregation ID CU for the Reporting_Month.

Filters

The following filters are applied at the account level before any aggregation takes place.

Account_Status IN ('OPEN','ACTIVE','DELINQUENT')

Product_Category = 'CREDIT_CARD'

Card_Type NOT IN ('CORPORATE','PREPAID')

Credit_Limit > 0

Statement_Month BETWEEN (Reporting_Month - 5) AND Reporting_Month

Account_Open_Date <= Reporting_Date

Customer_Segment <> 'STAFF'

Data_Quality_Flag = 'VALID'

Assumptions and Treatment of Special Cases

Customers with no eligible card: The variable is set to NULL and a missing indicator is not generated.

Zero credit limit: Accounts with a zero or missing limit are excluded by the filters, so no divide-by-zero case arises.

New accounts: Cards opened within the window contribute only for the months in which statements exist.

Closed cards: Cards closed during the window are kept for the months in which they were open.

Currency: All balances and limits are taken in the local reporting currency (INR). No conversion is applied.

Refresh frequency: Monthly, after month-end statement data is available in Table R.

Impact on Existing Variables

MAX_CC_UTIL_6M: Uses the same account filters. The change to the Credit_Limit logic will alter its values for customers with limit revisions.

AVG_CC_UTIL_3M: Shares the utilisation cap and floor treatment, so values may change for over-limit and credit balance cases.

CC_UTIL_TREND_FLAG: Compares the 3-month and 6-month averages, so it is affected indirectly by both of the changes above.

Confirmation Requested

Please confirm whether the above understanding of the variable, source tables, filters and derivation logic is correct. In particular, please confirm the following points:

The utilisation cap of 150% and the floor of 0 are acceptable.

The minimum requirement of 3 valid months out of 6 is acceptable.

Staff customers and corporate or prepaid cards should remain excluded.

The impacted variable list is complete.
