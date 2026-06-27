# BlackstoneChef 🔥

A CLI tool that generates Blackstone griddle recipes based on the ingredients you have on hand. Powered by Azure OpenAI.

## What It Does

You tell it what ingredients you have, how many people you're cooking for, and any preferences or constraints. It generates a structured recipe tailored specifically for the Blackstone griddle — including prep/cook times, ordered steps with temperatures and tips, ingredient amounts, and equipment needed.

## Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) for dependency management
- An Azure OpenAI resource with a chat completion deployment

## Setup

**1. Clone the repo and navigate to the project:**
```bash
cd BlackstoneChef
```

**2. Install dependencies:**
```bash
uv sync
```

**3. Create your `.env` file:**
```bash
cp .env.example .env
```

Fill in your Azure OpenAI values:
```
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_KEY=<your-key>
AZURE_OPENAI_API_VERSION=2024-10-21
AZURE_OPENAI_CHAT_DEPLOYMENT=<your-deployment-name>
```

## Usage

```bash
uv run python main.py
```

You'll be prompted to answer a few questions:

```
What ingredients do you have on hand? ground beef, tortillas, peppers, onion
How many servings? 4
Is there a cuisine type you would like to cook for? Mexican
Is there a cooking style you are aiming for? 
What do you not want to eat? 
What equipment do you have on hand? dome cover, spatula
```

Optional fields can be skipped by pressing enter.

The tool outputs a structured JSON recipe with:
- Prep and cook times
- Ingredient list with amounts and units
- Equipment needed
- Step-by-step instructions with griddle temperatures and tips per step
- Notes and variations

## Project Structure

```
BlackstoneChef/
├── main.py          # Entry point — wires CLI input to API call to output
├── cli.py           # Collects user input and builds a MealRequest
├── models.py        # Pydantic models: MealRequest, Recipe, Ingredient, Step
├── config.py        # pydantic-settings config layer, reads from .env
├── .env.example     # Template for required environment variables
└── .env             # Your real credentials (gitignored)
```

## How It Works

1. `cli.py` collects your inputs one at a time and validates them into a `MealRequest` object
2. `main.py` builds a system prompt (world-class Blackstone chef persona) and a user prompt from your `MealRequest`
3. The prompt is sent to Azure OpenAI with `response_format: json_object` to enforce structured output
4. The JSON response is validated against the `Recipe` Pydantic schema
5. The recipe is printed to the terminal as formatted JSON

## What's Next

- Pretty-print output (formatted text instead of raw JSON)
- Save recipes to a local file
- Favorite/recall past recipes
- Ingredient substitution suggestions