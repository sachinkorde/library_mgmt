# Campus Library Manager

Run the demo from this folder with `python main.py` (or `python3 main.py`).

## Reflection

### Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because it provides shared item behavior but does not choose a late-fee rate for every kind of item. If `DVD` does not implement the abstract `late_fee()` method, `DVD` is also abstract and Python raises a `TypeError` when you try to create a DVD object.

### What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

Reading `item.__available` outside the class raises `AttributeError` because Python name-mangles this attribute to discourage direct access. Calling `is_available()` gives code a safe, clear way to check the state without changing the private attribute directly.

### What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a class attribute shared by every library item, so it tracks the total number of created items. `self.title` is an instance attribute, so each object stores its own title.
