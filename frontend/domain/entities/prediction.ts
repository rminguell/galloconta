export interface PredictionResult {
  inputImage: string;
  resultImage: string;
  objectCount: number;
  boxes: number[][];
  imageWidth: number;
  imageHeight: number;
  imageStats: Record<string, number>;
}
