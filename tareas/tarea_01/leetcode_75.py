from typing import List


class Solution:
	def sortColors(self, nums: List[int]) -> None:
		"""
		Ordena in-place un arreglo con valores 0, 1 y 2 en un solo recorrido.
		No retorna nada; modifica nums directamente.
		"""
		left = 0
		current = 0
		right = len(nums) - 1

		while current <= right:
			if nums[current] == 0:
				nums[left], nums[current] = nums[current], nums[left]
				left += 1
				current += 1
			elif nums[current] == 2:
				nums[current], nums[right] = nums[right], nums[current]
				right -= 1
			else:
				current += 1
