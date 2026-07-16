import express from "express";
import { generateRecipes } from "../controllers/recipeController.js";

const router = express.Router();

router.post(
  "/generate",
  generateRecipes
);

export default router;