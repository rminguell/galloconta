import { PredictionResult } from "./prediction";

export interface Feedback {
  like: boolean;
  file: File;
  prediction: PredictionResult;
  sensitivity: number;
  duplicates: number;
  recalculations: number;
}
