import { mockRecommendations } from "@/data/mockRecommendations.js";

const wait = (milliseconds) =>
  new Promise((resolve) => window.setTimeout(resolve, milliseconds));

const occasionKeywords = [
  ["wedding", ["wedding", "ceremony", "reception"]],
  ["office", ["office", "work", "interview", "meeting", "professional"]],
  ["sports", ["gym", "workout", "running", "sport", "training"]],
  ["vacation", ["vacation", "holiday", "beach", "coast", "travel", "getaway"]],
  ["festive", ["festive", "festival", "celebration", "diwali", "traditional"]],
  ["party", ["party", "date", "evening", "night out", "birthday", "dinner"]],
  ["winter", ["winter", "cold", "layering"]],
];

function getOccasion(query) {
  const normalizedQuery = ` ${(query.toLowerCase().match(/[a-z]+/g) ?? []).join(" ")} `;
  return (
    occasionKeywords.find(([, keywords]) =>
      keywords.some((keyword) => normalizedQuery.includes(` ${keyword} `)),
    )?.[0] ?? "casual"
  );
}

function getGender(query) {
  const normalizedQuery = query.toLowerCase();
  if (/\b(woman|women|female|girl|her)\b/.test(normalizedQuery)) return "women";
  if (/\b(man|men|male|boy|his|him)\b/.test(normalizedQuery)) return "men";
  return null;
}

export async function getRecommendation(query) {
  const normalizedQuery = query.trim();
  if (!normalizedQuery) {
    throw new Error("Tell us a little about where you’re headed first.");
  }

  await wait(850);

  const occasion = getOccasion(normalizedQuery);
  const gender = getGender(normalizedQuery);
  const matchingLooks = mockRecommendations.filter(
    (look) =>
      look.occasion === occasion && (!gender || look.gender === gender),
  );
  if (gender && !matchingLooks.length) {
    throw new Error(
      `We don’t have a demo look for that combination yet. Try another occasion or remove the gender preference.`,
    );
  }
  const pool = matchingLooks.length
    ? matchingLooks
    : mockRecommendations.filter((look) => look.occasion === occasion);

  if (!pool.length) {
    throw new Error(
      "We don’t have a demo look for that occasion yet. Try casual, office, party, festive or vacation.",
    );
  }

  const words = normalizedQuery.toLowerCase().split(/\W+/).filter(Boolean);
  const bestMatch = pool.reduce((best, look) => {
    const searchableText = `${look.theme} ${look.palette} ${look.explanation}`.toLowerCase();
    const score = words.reduce(
      (total, word) => total + (word.length > 3 && searchableText.includes(word) ? 1 : 0),
      0,
    );
    return score > best.score ? { look, score } : best;
  }, { look: pool[0], score: -1 });

  return {
    ...bestMatch.look,
    source: "mock",
  };
}
