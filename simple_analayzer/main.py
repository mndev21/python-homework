def read_config_value(key):
	
	with open('config/config.txt', 'r') as f:
		for line in f:
			key, value = line.strip().split(' = ')
			if key == 'interval':
				return int(value)


def read_interval():
	return read_config_value('interval')


def read_sequence_length():
	return read_config_value('sequence_length')


def main():
	# Read and print values to confirm the config reading works.
	interval = read_interval()
	sequence_length = read_sequence_length()

	print(f"interval = {interval}")
	print(f"sequence_length = {sequence_length}")


if __name__ == "__main__":
	main()

