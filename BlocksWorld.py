class BlocksWorld:
    def __init__(self):
        # Representasi posisi blok menggunakan list/stack
        # Indeks 0 adalah dasar (lantai)
        self.stacks = {
            'stack1': ['A', 'B'],
            'stack2': ['F', 'G'],
            'stack3': ['J', 'I', 'E'],
            'stack4': ['H', 'D'],
            'stack5': ['C'],
            'arm': None  # Robot arm kosong di awal
        }

    def pickup(self, block):
        """Mengambil blok dari meja/lantai"""
        for s_name, stack in self.stacks.items():
            if s_name != 'arm' and stack and stack[-1] == block and len(stack) == 1:
                self.stacks['arm'] = stack.pop()
                print(f"Action: PICKUP({block})")
                return
        raise Exception(f"Cannot pickup {block}")

    def unstack(self, block, target):
        """Mengambil blok dari atas blok lain"""
        for s_name, stack in self.stacks.items():
            if s_name != 'arm' and len(stack) > 1 and stack[-1] == block and stack[-2] == target:
                self.stacks['arm'] = stack.pop()
                print(f"Action: UNSTACK({block}, {target})")
                return
        raise Exception(f"Cannot unstack {block} from {target}")

    def stack(self, block, target):
        """Menaruh blok di atas blok lain"""
        if self.stacks['arm'] == block:
            for s_name, stack in self.stacks.items():
                if s_name != 'arm' and stack and stack[-1] == target:
                    stack.append(self.stacks['arm'])
                    self.stacks['arm'] = None
                    print(f"Action: STACK({block}, {target})")
                    return
        raise Exception(f"Cannot stack {block} on {target}")

    def display(self):
        print("Current State:", {k: v for k, v in self.stacks.items() if v})

# --- Eksekusi berdasarkan instruksi di gambar ---

world = BlocksWorld()
print("INITIAL STATE:")
world.display()
print("-" * 30)

# Urutan perintah dari gambar:
world.pickup('C')
world.stack('C', 'B')

world.unstack('D', 'H')
world.stack('D', 'C')

world.unstack('E', 'I')
world.stack('E', 'D')

world.unstack('I', 'J')
world.stack('I', 'H')

world.pickup('J')
world.stack('J', 'I')

print("-" * 30)
print("GOAL STATE ACHIEVED:")
world.display()