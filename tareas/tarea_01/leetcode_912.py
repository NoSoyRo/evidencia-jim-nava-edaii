from typing import List
import random


class Solution:
	def sortArray(self, nums: List[int]) -> List[int]:
		"""Ordena el arreglo usando Quick Sort recursivo in-place."""
		if len(nums) <= 1:
			return nums

		self._quick_sort(nums, 0, len(nums) - 1)
		return nums

	def _quick_sort(self, nums: List[int], low: int, high: int) -> None:
		if low >= high:
			return

		pivot_index = random.randint(low, high)
		nums[pivot_index], nums[high] = nums[high], nums[pivot_index]
		p = self._partition(nums, low, high)

		self._quick_sort(nums, low, p - 1)
		self._quick_sort(nums, p + 1, high)

	def _partition(self, nums: List[int], low: int, high: int) -> int:
		pivot = nums[high]
		i = low - 1

		for j in range(low, high):
			if nums[j] <= pivot:
				i += 1
				nums[i], nums[j] = nums[j], nums[i]

		nums[i + 1], nums[high] = nums[high], nums[i + 1]
		return i + 1
