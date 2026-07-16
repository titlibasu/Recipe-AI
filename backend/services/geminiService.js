import { GoogleGenAI } from "@google/genai";
import dotenv from "dotenv";

dotenv.config();

const ai = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
});


export async function getRecipesFromAI(ingredients) {
  try {

    const prompt = `
You are a professional chef.

Ingredients:
${ingredients.join(", ")}

Generate exactly 5 different recipes.

For each recipe provide:

- name
- description
- ingredients
- steps
- calories
- protein
- carbs
- fat

Return ONLY valid JSON.

Format:

[
  {
    "name": "",
    "description": "",
    "ingredients": [],
    "steps": [],
    "calories": 0,
    "protein": 0,
    "carbs": 0,
    "fat": 0
  }
]
`;

    const response = await ai.models.generateContent({
      model: "gemini-2.0-flash",
      contents: prompt,
    });


    let text = response.text;


    // Remove markdown if Gemini returns ```json
    text = text
      .replace(/```json/g, "")
      .replace(/```/g, "")
      .trim();


    return JSON.parse(text);


  } catch (error) {

    console.error(
      "Gemini Error:",
      error.message
    );

    throw error;
  }
}