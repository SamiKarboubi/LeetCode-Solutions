class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        heap = []

        # Échange deux éléments dans le heap
        def perm(i, j):
            heap[i], heap[j] = heap[j], heap[i]

        # Ajoute un élément au heap et remonte si nécessaire
        def add_to_heap(val):
            heap.append(val)
            i = len(heap) - 1
            ind_parent = (i - 1) // 2
            while i > 0 and heap[ind_parent] < heap[i]:
                perm(i, ind_parent)
                i = ind_parent
                ind_parent = (i - 1) // 2

        # Heapify descendant : remet le parent à sa place après extraction
        def drop_element(i, taille):
            while True:
                indFG = 2*i + 1
                indFD = 2*i + 2
                plus_grand = i

                if indFG < taille and heap[indFG] > heap[plus_grand]:
                    plus_grand = indFG
                if indFD < taille and heap[indFD] > heap[plus_grand]:
                    plus_grand = indFD

                if plus_grand == i:
                    break
                perm(i, plus_grand)
                i = plus_grand

        # Construire le max-heap
        for num in nums:
            add_to_heap(num)

        taille = len(nums)
        # Extraire la racine k-1 fois
        for _ in range(k-1):
            taille -= 1
            perm(0, taille)       # Mettre le max à la fin
            drop_element(0, taille)  # Réparer le heap

        return heap[0]  # Le kᵉ plus grand est maintenant à la racine
