d = {}
d.setdefault("Roll-no", set()).update([1, 2, 3, 4, 5])
print(d)
d.setdefault("Roll-no", set()).update([8, 9])
print(d)