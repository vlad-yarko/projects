import asyncio
import pprint
from aiohttp import ClientSession


async def main():
    async with ClientSession(base_url='https://api.novaposhta.ua/v2.0/json/') as session:
        
        
        # payload = {
        #     "apiKey": "7a1743374b7c8a196e5d4575d65cbaaa",
        #     "modelName": "AddressGeneral",
        #     "calledMethod": "getCities",
        #     "methodProperties": {
        #         "Page": "71" # limit
        #     }
        # }
        
        
        # GET ALL LOCALITIES 
        # payload = {
        #     "apiKey": "7a1743374b7c8a196e5d4575d65cbaaa",
        #     "modelName": "AddressGeneral",
        #     "calledMethod": "getCities",
        #     "methodProperties": {
        #         "Page": "71" # limit
        #     }
        # }
        # GET ALL STREETS
        payload = {
            "apiKey": "7a1743374b7c8a196e5d4575d65cbaaa",
            "modelName": "AddressGeneral",
            "calledMethod": "getWarehouses",
            "methodProperties": {
                "Page": 83 # limit 81
            }
        }
        
        
        # payload = {
        #     "apiKey": "7a1743374b7c8a196e5d4575d65cbaaa",
        #     "modelName": "InternetDocument",
        #     "calledMethod": "getDocumentPrice",
        #     "methodProperties": {
        #         "CitySender": "fc5f1e3c-928e-11e9-898c-005056b24375",
        #         "CityRecipient": "8e1718f5-1972-11e5-add9-005056887b8d",
        #         "Weight": "1",  # у кг
        #         "ServiceType": "WarehouseWarehouse",  # або DoorsWarehouse, WarehouseDoors, DoorsDoors
        #         "Cost": "500",  # вартість товару для страховки
        #         "CargoType": "Parcel",
        #         "SeatsAmount": "1",  # кількість місць
        #         "RedeliveryCalculate": {
        #             "CargoType": "Money",
        #             "Amount": "500.1"  # якщо післяплата, сума післяплати
        #         },
        #         "PayerType": "Recipient"  # хто платить: Sender / Recipient / ThirdPerson
        #     }
        # }
        
        # TRACKING
        # payload = {
        #     "apiKey": "7a1743374b7c8a196e5d4575d65cbaaa",
        #     "modelName": "TrackingDocument",
        #     "calledMethod": "getStatusDocuments",
        #     "methodProperties": {
        #         "Documents": [
        #             {
        #                 "DocumentNumber": "20451196055863",
        #                 "Phone": "380967622046"
        #             }
        #         ]
        #     }
        # }
        
        # payload = {
        #     "apiKey": "7f188636ae46cbfae03f9fdc3f64a6f6",
        #     "modelName": "Counterparty",
        #     "calledMethod": "save",
        #     "methodProperties": {
        #         "CounterpartyType": "PrivatePerson",
        #         "CounterpartyProperty": "Recipient",
        #         "FirstName": "Євген",
        #         "LastName": "Дводненко",
        #         "MiddleName": "Іваночич",
        #         "Phone": "380958005215",
        #         "Email": "evgendvodnenko@gmail.com",
        #         "CityRef": "615019a2-6c11-11e1-a983-0026b97ed48a"
        #     }
        # }
        
        # payload = {
        #     "apiKey": "7a1743374b7c8a196e5d4575d65cbaaa",
        #     "modelName": "InternetDocument",
        #     "calledMethod": "save",
        #     "methodProperties": {
        #         "NewAddress": "1",  # 1 = new, 0 = existing
        #         "PayerType": "Recipient",  # or "Sender"
        #         "PaymentMethod": "Cash",  # or "NonCash"
        #         "CargoType": "Parcel",  # or "Parcel", "Documents"
        #         "Weight": "1.4",
        #         "ServiceType": "WarehouseWarehouse",  # or "DoorsWarehouse", etc.
        #         "SeatsAmount": "1",
        #         "Description": "Painting",
        #         "Cost": "200",  # cost of product (used for insurance)
        #         "CitySender": "8d5a980d-391c-11dd-90d9-001a92567626",
        #         "Sender": "aac7898f-7f43-11ef-bcd0-48df37b921da",
        #         "SenderAddress": "041e063c-a8a8-11ef-98f8-d4f5ef0df2b9",
        #         "ContactSender": "aac805b2-7f43-11ef-bcd0-48df37b921da",
        #         "SendersPhone": "380967622046",
        #         "CityRecipient": "00065608-4079-11de-b509-001d92f78698",
        #         "Recipient": "aade1322-7f43-11ef-bcd0-48df37b921da",
        #         "RecipientAddress": "bba2acc8-135e-11ef-98f8-d4f5ef0df2b9",
        #         "ContactRecipient": "ff328b77-552e-11f0-a1d5-48df37b921da",
        #         "RecipientsPhone": "380932049598",
        #         "BackwardDeliveryData": [
        #                 {
        #                     "PayerType": "Recipient",
        #                     "CargoType": "Money",
        #                     "RedeliveryString": "200",
        #                     "RecipientBankCard": "4441114432524187"
        #                 }]
        #     }
        # }
        
        
        # payload = {
        #     "modelName": "Counterparty",
        #     "calledMethod": "getCounterparties",
        #     "methodProperties": {
        #         "CounterpartyProperty": "Sender",
        #         "Page": "1",
        #         "Limit": "10"
        #     },
        #     "apiKey": "7f188636ae46cbfae03f9fdc3f64a6f6"
        # }
        
#         payload = {
#             "modelName": "ContactPerson",
#             "calledMethod": "getContactPersonsList",
#             "methodProperties": {
#                 "CounterpartyRef": "0698a528-577f-11f0-a1d5-48df37b921da"
#             },
#             "apiKey": "7f188636ae46cbfae03f9fdc3f64a6f6"
# }
        
        
        async with session.post(url='', json=payload) as response:
            data = await response.json()
            return data
            # print(len(data.get("data")))
            # o = 0
            # for i in data.get("data"):
            #     o += 1
            #     print(o)
            return data["data"]


pprint.pp(asyncio.run(main()), indent=4)
