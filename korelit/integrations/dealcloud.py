# korelit/integrations/dealcloud.py

class DealCloudAPI:
    async def get_deal_pipeline(self, deal_id):
        print(f"Getting deal pipeline for deal {deal_id} from DealCloud")
        return {"id": deal_id, "documents": ["doc1.pdf", "doc2.xlsx"]}

dealcloud_api = DealCloudAPI()
