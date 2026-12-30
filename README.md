# SmartCart

Run all eight checkout tests from the project folder with Python 3.

```powershell
py -m unittest -v
```

On macOS or Linux use `python3 -m unittest -v`. No additional packages are required.

## Checkout rules

- Multiply each unit price by the ordered quantity and add the results.
- Apply discounts as percentages of the total.
- Charge 40 for shipping below 500. Shipping is free from 500 inclusive.
- Reject nonpositive quantities and leave the cart unchanged.

## CodeAssist demo

Use a new test repository. Upload the contents of the main ZIP at the repository root.
Create prod from main. Start watching the repository in CodeAssist and wait for the first check.
Replace cart.py on prod with the prod copy. Open a pull request from prod into main.
Open the notification and analyze the PR. Check each correction before approving it.

The prod branch also introduces item_count, which returns the total number of units.
Keep this feature when correcting the checkout calculations so the PR still adds useful code.
After correction, run all eight tests again and verify the new function with the following command.

```powershell
py -c "from cart import item_count; assert item_count([{'quantity': 2}, {'quantity': 3}]) == 5"
```
