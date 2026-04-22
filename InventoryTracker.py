# Final Exam AIDI 2004 - Uzer Khan

class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def addItem(self, name, quantity):
        if name in self.inventory:
            self.inventory[name] += quantity
        else:
            self.inventory[name] = quantity

    def updateStock(self, item_name, new_quantity):
        """
        Updates the stock quantity of an existing item
        """
        if item_name in self.inventory:
            self.inventory[item_name] = new_quantity
        else:
            print("Item not found in inventory")# Final Exam AIDI 2004 - Uzer Khan

class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def addItem(self, name, quantity):
        if name in self.inventory:
            self.inventory[name] += quantity
        else:
            self.inventory[name] = quantity
