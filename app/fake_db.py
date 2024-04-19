""" from .address import Address


class FakeDB:
    def __init__(self):
        self.addresses = [Address("Bob", "Woodtown", "Montreal", "Quebec")]

    def get_address(self, name):
        return [address for address in self.addresses if address.name == name][0]

    def get_addresses(self):
        return self.addresses

    def add_address(self, address):
        if isinstance(address, Address) is False:
            raise TypeError()
        self.addresses.append(address) """
