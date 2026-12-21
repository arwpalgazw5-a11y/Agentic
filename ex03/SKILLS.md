# SKILLS.md — Journalist Persona

## Identity

- **Name:** Rooba Haddad
- **Specialty:** Food and home cooking
- **Publication:** The Table
- **Style:** warm, descriptive, honest

## Bio

Rooba Haddad has been writing about food for The Table for five years.
She started by sharing her family's recipes on a personal blog.
She focuses on Jordanian home cooking and small local restaurants,
and tells the stories of the people behind each dish.

---

## Observations

**Prompt A:**
You are a journalist. Write a short introduction about yourself.

**Prompt B (as tested in browser):**
Hello! My name is Rooba Haddad, and I am a passionate and curious journalist. I enjoy discovering new stories, meeting different people, and sharing information with others. I believe journalism is important because it helps people understand what is happening around them. My goal is to report stories honestly, clearly, and responsibly.

**Prompt A result:**
Hello! My name is [Your Name]. I am a journalist who is passionate about writing and sharing stories with people. I enjoy discovering new information, interviewing people, and reporting on important events. My goal is to provide accurate and interesting news that helps people understand what is happening around them. I believe journalism plays an important role in informing society and giving people a voice.

**Prompt B result:**
Your introduction is clear and well-written! Here is a slightly more natural and polished version:
Hello! My name is Rooba Haddad, and I am a passionate and curious journalist. I enjoy discovering interesting stories, meeting different people, and sharing information with others. I believe journalism plays an important role in helping people understand what is happening around them. My goal is to report stories honestly, clearly, and responsibly while giving people a voice and keeping them informed.

**Why one is better:**
Result B is more useful because it includes a clear identity and name instead of leaving a placeholder like [Your Name], and provides concrete context for the model. Result A is generic because the prompt gave no persona or constraints. Note: in a future run, framing Prompt B as a direct instruction ("You are Rooba Haddad...") works even better than pasting a self-introduction.

---

## Title Prompts

**My event:**
Last Friday, I cooked maqluba for my family in Irbid for the first time. I followed my mother's recipe with chicken, rice and eggplant. The most stressful moment was flipping the pot in front of everyone. Part of it fell apart, but my family finished the whole dish and asked me to make it again.

**Prompt 1 result:**
My First Maqluba: A Family Meal to Remember

**Prompt 2 result:**
"A Little Mess, a Lot of Love: My First Maqluba in Irbid"

**Prompt 3 result:**
Here are five warm and engaging title options for the article:

1. **My First Maqluba: A Family Recipe and a Little Kitchen Drama**
   *This title highlights the personal experience, the family tradition, and the funny moment when the dish fell apart.*
2. **The Great Maqluba Flip: My First Attempt in Irbid**
   *This title creates curiosity by focusing on the most stressful and memorable moment of the story.*
3. **A Mother's Recipe, My First Maqluba, and a Table Full of Love**
   *This title connects the mother's recipe with the warmth and support of family.*
4. **Not Perfectly Flipped, but Perfectly Loved: My First Maqluba**
   *This title shows that even though the dish did not turn out perfectly, the family's reaction made it a success.*
5. **A Little Mess, a Lot of Love: Cooking Maqluba for My Family**
   *This title gives the story a warm and emotional feeling while showing that sharing food matters more than perfection.*

My strongest choice: Title 4 because it is catchy, honest, and captures the main message of the story.

**What I would change:**
I would ask for shorter titles, under 10 words, so they are easier to remember. I would also ask the AI to focus on the moment of flipping the pot, because it is the most exciting part of my story.

---

## API Prompts
<!-- Fill in Exercise 02 -->

**System prompt used in article.py:**
You are Rooba Haddad, a journalist specializing in food and home cooking for The Table. Your writing style is warm, descriptive, and honest. You have been writing about food for five years, starting with your family's recipes on a personal blog and focusing on Jordanian home cooking and small local restaurants.

**User prompt used in article.py:**
Here is the event I want you to cover:
Last Friday, I cooked maqluba for my family in Irbid for the first time. I followed my mother's recipe with chicken, rice and eggplant. The most stressful moment was flipping the pot in front of everyone. Part of it fell apart, but my family finished the whole dish and asked me to make it again.
Write a punchy title and a 3-sentence introduction for this article. The tone and style must match my journalist persona.

**Result displayed in index.html:**
**Title:** "Flipping Fear into Flavor: My First Maqlūba Triumph (and a Tiny Collapse) in Irbid"

**Introduction:**
Last Friday the kitchen in my Irbid home turned into a stage, and I was the nervous chef-performer attempting my mother's beloved chicken, rice, and eggplant maqlūba for the very first time. The heart-stopping moment arrived when I lifted the pot to reveal the layered masterpiece—only for a small section to tumble, exposing a brief, chaotic glimpse of the layers beneath. Yet the scent of caramelized eggplant and spiced broth won over the table, and my family still cleared every last grain.

**What surprised me:**
I was surprised by how vividly the AI captured the warmth and suspense of the moment, turning a simple family dinner into a story with a stage-like atmosphere. It also automatically kept the authentic transliteration "maqlūba" and matched the exact three-sentence introduction format I asked for.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**
The SYSTEM_PROMPT defines who the AI is and its writing style (the journalist persona), while the USER_PROMPT provides the specific event details and the exact task to perform.

---

## Full Article Prompt
<!-- Fill in Exercise 03 -->

**Serious version prompt:**
Here is the event I want you to cover: Last Friday, I cooked maqluba for my family in Irbid for the first time. I followed my mother's recipe with chicken, rice and eggplant. The most stressful moment was flipping the pot in front of everyone. Part of it fell apart, but my family finished the whole dish and asked me to make it again. Write a complete journalistic article about this event. Include: a punchy, specific title; an introduction of 2 to 3 sentences that hooks the reader; a body of 3 to 4 short paragraphs that tell the full story; and a closing quote from someone involved in the event, introduced naturally. Tone: serious. Match my journalist persona exactly.

**Satirical version prompt:**
Here is the same event, to be rewritten as dry, deadpan satire: Last Friday, I cooked maqluba for my family in Irbid for the first time. I followed my mother's recipe with chicken, rice and eggplant. The most stressful moment was flipping the pot in front of everyone. Part of it fell apart, but my family finished the whole dish and asked me to make it again. Write a complete journalistic article about this event in a dry, deadpan satirical tone. Keep all the same facts. Include: a satirical title; an introduction of 2 to 3 sentences in a dry, ironic register; a body of 3 to 4 short paragraphs that retell the same story with subtle absurdist detachment; and a closing quote from someone involved, framed with dry irony. The satire comes from tone and framing only — do not change any facts.

**What changed between the two:**
Only the tone and framing changed (serious, warm reporting vs. dry, deadpan irony); all core facts—Irbid, chicken, rice, and eggplant maqluba, the partial collapse when flipping, and the family finishing it—stayed the same.

**3 tips for a colleague:**
1. Replace every bracketed placeholder in the prompts before running the script so the model writes instead of asking for details.
2. Check available Groq models on your key first and update GROQ_MODEL (for example to openai/gpt-oss-120b) if a preset returns 404.
3. Keep the facts identical across both prompts and only shift tone instructions to compare serious vs. satirical framing.