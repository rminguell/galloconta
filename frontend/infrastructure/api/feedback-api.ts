import { Feedback } from "@/domain/entities/feedback";
import { apiClient } from "./api-client";

export async function sendFeedback({
  like,
  file,
  prediction,
  sensitivity,
  duplicates,
  recalculations,
}: Feedback): Promise<void> {
  const formData = new FormData();
  formData.append("like", String(like));
  formData.append("param_1", Math.round(sensitivity * 100).toString());
  formData.append("param_2", Math.round(duplicates * 100).toString());
  formData.append("recalculations", String(recalculations));
  formData.append("image_width", String(prediction.imageWidth));
  formData.append("image_height", String(prediction.imageHeight));
  formData.append("boxes", JSON.stringify(prediction.boxes));
  formData.append("image_stats", JSON.stringify(prediction.imageStats));
  // La foto solo sale del navegador otra vez si el voto es negativo.
  if (!like) formData.append("file", file);

  await apiClient.post("/feedback", formData);
}
