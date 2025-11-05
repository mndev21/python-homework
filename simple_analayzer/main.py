import os
import time
import random
from analayzer import Analyzer


def _config_path():
	return os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config', 'config.txt')


def read_config_value(key):
	path = _config_path()
	with open(path, 'r') as f:
		for line in f:
			if '=' not in line:
				continue
			k, v = line.strip().split('=', 1)
			if k.strip() == key:
				val = v.strip()
				try:
					return int(val)
				except ValueError:
					return val
	return None


def read_interval():
	return read_config_value('interval')


def read_sequence_length():
	return read_config_value('sequence_length')


def main():
	a = Analyzer()
	interval = read_interval()
	sequence_length = read_sequence_length()

	if interval is None or sequence_length is None:
		raise RuntimeError('config must provide both interval and sequence_length')

	print(f"interval = {interval}")
	print(f"sequence_length = {sequence_length}")

	while True:
		num = random.randint(1, 100)
		a.add_number(num)

		while len(a.numbers) > sequence_length:
			a.numbers.pop(0)

		now = time.localtime()

		a.save_to_file()

		print(f"added: {num} | total={len(a.numbers)} | even={a.even_count()} | odd={a.odd_count()} | highest={a.highest_number()} | increasing_pairs={a.increasing_pairs()} | average={a.average()} | range_diff={a.range_diff()}")

		if len(a.numbers) == sequence_length and now.tm_sec == 0:
			print('Reached sequence_length and full minute (seconds == 00). Exiting.')
			print("Small chnage!!!")
			break

		time.sleep(interval)

if __name__ == "__main__":
	main()

