import { Feedback } from "@/domain/entities/feedback";
import { PredictionResult } from "@/domain/entities/prediction";

export interface PredictionService {
  predict(
    file: File,
    sensitivity: number,
    duplicates: number
  ): Promise<PredictionResult>;
}

export interface FeedbackService {
  sendFeedback(feedback: Feedback): Promise<void>;
}
