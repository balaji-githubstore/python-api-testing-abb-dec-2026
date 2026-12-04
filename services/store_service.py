from services.base_service import BaseService


class StoreService(BaseService):
    RESOURCE = "/v2/store"

    def place_order(self, payload):
        return self.post(f"{self.RESOURCE}/order", json=payload)

    def get_purchase_order(self, order_id):
        return self.get(f"{self.RESOURCE}/order/{order_id}")

    def delete_purchase_order(self, order_id):
        return self.delete(f"{self.RESOURCE}/order/{order_id}")

    def get_inventory_by_status(self):
        return self.get(f"{self.RESOURCE}/order/inventory")
