class Chip:
    def __init__(self, chip_id, owner, location):
        self.chip_id = chip_id
        self.owner = owner
        self.location = location

    def __repr__(self):
        return f"Chip({self.chip_id}, Owner={self.owner}, Location={self.location})"

class ChipTracker:
    def __init__(self):
        self.chips = {}

    def add_chip(self, chip):
        self.chips[chip.chip_id] = chip

    def move_chip(self, chip_id, new_owner, new_location):
        if chip_id in self.chips:
            chip = self.chips[chip_id]
            chip.owner = new_owner
            chip.location = new_location

    def report(self):
        for chip in self.chips.values():
            print(chip)

# Example usage
tracker = ChipTracker()
tracker.add_chip(Chip("001", "AgentX", "Warehouse"))
tracker.add_chip(Chip("002", "AgentY", "Vault"))

tracker.move_chip("001", "AgentZ", "Field")
tracker.report()
