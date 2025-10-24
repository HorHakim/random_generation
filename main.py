from hashlib import sha256
import time

class RandomSelector:
	def __init__(self, seed=None):
		if seed :
			self.seed = str(seed)
		else:
			self.seed = str(time.time())

	def get_random_value(self, min_value, max_value):
		random_percentage = (int(sha256(self.seed.encode('utf-8')).hexdigest(), 16) % 101) / 100
		
		position_between_min_max = (max_value - min_value) * random_percentage
		random_value = min_value + position_between_min_max


		print(int(random_value))
		new_seed = float(self.seed) + 1
		self.seed = str(new_seed)


	def get_random_selection(self, list_of_values):
		random_percentage = (int(sha256(self.seed.encode('utf-8')).hexdigest(), 16) % 101) / 100
		
		random_index = int(len(list_of_values) * random_percentage)

		print(list_of_values[random_index])
		new_seed = float(self.seed) + 1
		self.seed = str(new_seed)

L = [70, 20, 72, 93, 12, 35, 84, 31, 59, 68]

random_gen_object = RandomSelector(seed=1997)
# random_gen_object.get_random_value(min_value=15, max_value=100)
random_gen_object.get_random_selection(list_of_values=L)