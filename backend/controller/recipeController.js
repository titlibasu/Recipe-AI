import { getRecipesFromAI } from "../services/geminiService.js";

export const generateRecipes = async (req, res) => {
  try {
    const { ingredients } = req.body;

    if (!ingredients || ingredients.length === 0) {
      return res.status(400).json({
        success: false,
        message: "Ingredients are required",
      });
    }

    const recipes = await getRecipesFromAI(
      ingredients
    );

    res.json({
      success: true,
      recipes,
    });
  } catch (error) {
    console.log(error);

    res.status(500).json({
      success: false,
      message: error.message,
    });
  }
};