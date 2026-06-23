from transformers import CLIPProcessor, CLIPModel
import torch
import numpy as np


class FashionEmbedder:

    def __init__(
        self,
        model_name="openai/clip-vit-base-patch32"
    ):

        self.processor = CLIPProcessor.from_pretrained(
            model_name
        )

        self.model = CLIPModel.from_pretrained(
            model_name
        )

        self.device = (
            "cuda"
            if torch.cuda.is_available()
            else "cpu"
        )

        self.model.to(self.device)
        self.model.eval()

    def embed_text(self, text):

        inputs = self.processor(
            text=[text],
            return_tensors="pt",
            padding=True,
            truncation=True
        )

        input_ids = inputs["input_ids"].to(self.device)
        attention_mask = inputs["attention_mask"].to(self.device)

        with torch.no_grad():

            text_features = self.model.get_text_features(
                input_ids=input_ids,
                attention_mask=attention_mask
            )

        text_features = text_features.cpu().numpy()

        text_features = text_features / np.linalg.norm(
            text_features,
            axis=1,
            keepdims=True
        )

        return text_features[0]