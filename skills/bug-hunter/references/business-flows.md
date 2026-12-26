# Scenarios by business flow

Pick those that exist in the application. After each scenario, recheck the rules that must always hold.

## Sign-up and login
- The same email with uppercase letters, spaces, or a `+tag`. Are national and international (`+country code`) phone number formats treated as the same?
- Signing up with an email already linked to a Google login.
- Verification or reset links used twice, expired, opened on another device.
- After a password change, do old sessions survive? After logout, does the back button show data?
- An account disabled while logged in.

## Cart and checkout
- Price changed, product deleted, or stock gone after being added to the cart.
- Two people buying the last item at the same time.
- Quantity 0, negative, fractional, very large.
- Changing the cart in another tab while the payment page is open.
- Rounding of discounts and tax: do the lines add up to the total?

## Payment (sandbox)
- Payment succeeds but the browser is closed before returning.
- Clicking pay twice. Paying for the same order through two methods.
- Paying right after the order expires or is cancelled.
- Notifications arriving twice, late, or out of order.
- Underpaid or overpaid amounts.
- Partial refund, double refund, refund after stock is returned.

## Promos and points
- A single-use coupon used twice concurrently or through two accounts.
- Exactly at the minimum spend, then items removed after the coupon is applied.
- Refunding an order with a coupon: how much money comes back? Are points withdrawn?
- Stacking promos until the total is zero or negative.
- A coupon ends at 23:59 in whose time zone?

## Stock
- Sales, returns, cancellations, and manual corrections at the same time.
- Is stock held by unpaid orders released on time?
- An item is deleted although it is in old orders: is the history still right?

## Booking and scheduling
- Two bookings for the same slot, or partially overlapping.
- Crossing midnight. Starting exactly when another ends.
- Provider and customer in different time zones, and daylight saving changes (missing or repeated hours).
- The provider changes working hours after bookings exist.

## Multi-level approval
- The creator approves their own submission.
- Content changed after approval.
- The approver is on leave, has left, or is demoted. Two approvers press the button at the same time.

## Point of sale and operations
- Offline then reconnected: duplicate or lost transactions?
- A void after closing the shift. Manual discounts without permission.
- Cash in the drawer compared with the report. Which day does a transaction at exactly midnight belong to?

## Subscriptions
- Upgrading and downgrading mid-period, cancelling then returning.
- A failed card: when is access revoked?
- Started on January 31: on what date is the February bill?
- Downgrading when data exceeds the new plan's limit.

## Reports and exports
- Report totals equal the sum of raw transactions, including refunds and cancellations.
- Does the date filter include the last day?
- Exports respect permissions and filters. Cells starting with `=`, `+`, `-`, `@` are not executed as formulas.

## Deleting and editing
- Deleting a customer with outstanding invoices. Deleting a category still in use.
- Two admins editing the same data: does the last one overwrite without warning?

## Notifications
- Sent twice, to the wrong person, or for an order already cancelled.
- Content that includes unnecessary personal data.
