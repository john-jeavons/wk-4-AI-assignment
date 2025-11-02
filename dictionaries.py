from typing import Any, Dict, Iterable, List, Literal, Optional


def sort_dicts_by_key(
	dicts: Iterable[Dict[str, Any]],
	key: str,
	*,
	reverse: bool = False,
	missing: Literal['last', 'first', 'raise'] = 'last',
) -> List[Dict[str, Any]]:
	"""Return a new list of dictionaries sorted by a specified key.

	Parameters
	- dicts: iterable of dictionaries to sort
	- key: dictionary key to sort by
	- reverse: if True, sort descending
	- missing: how to handle dictionaries missing the key:
		- 'last'  : treat missing as greater than any present value (default)
		- 'first' : treat missing as less than any present value
		- 'raise' : raise KeyError if any dict is missing the key

	Notes
	- Values for `key` must be mutually comparable (e.g., all numbers or all strings).
	  If incomparable types are mixed, Python will raise a TypeError during sorting.

	Returns a new list (does not modify the input iterable).

	Examples
	>>> data = [{'name': 'c', 'v': 3}, {'name': 'a', 'v': 1}, {'name': 'b', 'v': 2}]
	>>> sort_dicts_by_key(data, 'v')
	[{'name': 'a', 'v': 1}, {'name': 'b', 'v': 2}, {'name': 'c', 'v': 3}]

	>>> data2 = [{'id': 1}, {'id': 3}, {}]
	>>> sort_dicts_by_key(data2, 'id', missing='first')
	[{}, {'id': 1}, {'id': 3}]

	"""
	if missing not in ('last', 'first', 'raise'):
		raise ValueError("missing must be one of: 'last', 'first', 'raise'")

	# Choose key function based on missing policy
	if missing == 'raise':
		def _keyfn(d: Dict[str, Any]):
			if key not in d:
				raise KeyError(f"Key '{key}' missing in dict: {d}")
			return d[key]

	elif missing == 'last':
		# present -> (0, value); missing -> (1, None) so missing sort after present
		def _keyfn(d: Dict[str, Any]):
			if key in d:
				return (0, d[key])
			return (1, None)

	else:  # missing == 'first'
		# missing -> (0, None); present -> (1, value) so missing sort before present
		def _keyfn(d: Dict[str, Any]):
			if key in d:
				return (1, d[key])
			return (0, None)

	# Return a new sorted list (stable sort)
	return sorted(list(dicts), key=_keyfn, reverse=reverse)


if __name__ == '__main__':
	# Simple demo when run as a script
	sample = [
		{'name': 'Alice', 'age': 30},
		{'name': 'Bob'},
		{'name': 'Carol', 'age': 25},
		{'name': 'Dave', 'age': 35},
	]

	print('Original:')
	print(sample)
	print('\nSorted by age (missing last):')
	print(sort_dicts_by_key(sample, 'age'))
	print('\nSorted by age (missing first):')
	print(sort_dicts_by_key(sample, 'age', missing='first'))
	print('\nSorted by name descending:')
	print(sort_dicts_by_key(sample, 'name', reverse=True))

