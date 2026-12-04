from services.base_service import BaseService

"""
add method for all services under pet https://petstore.swagger.io/#/

"""


class PetService(BaseService):
    RESOURCE = "/v2/pet"

    def add_pet(self, payload):
        return self.post(self.RESOURCE, json=payload)

    def update_pet(self, payload):
        return self.put(self.RESOURCE, json=payload)

    def get_pet(self, pet_id):
        return self.get(f"{self.RESOURCE}/{pet_id}")

    def delete_pet(self, pet_id):
        return self.delete(f"{self.RESOURCE}/{pet_id}")

    def find_pet_by_status(self, status):
        # return self.get(f"{self.RESOURCE}/findByStatus?status={status}")
        return self.get(f"{self.RESOURCE}/findByStatus", params={"status": status})

    # def upload_pet_image()

    # will start at 3:35 PM IST
