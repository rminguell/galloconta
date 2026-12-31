"use client";

import { useState } from "react";
import { Feedback } from "@/domain/entities/feedback";
import { sendFeedback as sendFeedbackApi } from "@/infrastructure/api/feedback-api";

export function useFeedback() {
  const [isSubmitting, setIsSubmitting] = useState(false);

  const sendFeedback = async (feedback: Feedback): Promise<void> => {
    if (isSubmitting) return;
    setIsSubmitting(true);
    try {
      await sendFeedbackApi(feedback);
    } finally {
      setIsSubmitting(false);
    }
  };

  return { sendFeedback, isSubmitting };
}
