import React from "react";
import { examplePrompts } from "@/data/mockRecommendations.js";

export default function StylistForm({
  query,
  onQueryChange,
  onSubmit,
  isLoading,
}) {
  return (
    <section className="stylist-section" id="stylist" aria-labelledby="stylist-title">
      <div className="stylist-intro">
        <span className="eyebrow"><span className="status-dot" /> YOUR PERSONAL STYLE DESK</span>
        <h2 id="stylist-title">A good look starts<br />with a little context.</h2>
        <p>Tell us what’s on your calendar. We’ll put together a considered look for the occasion.</p>
        <div className="prompt-suggestions" aria-label="Example prompts">
          <span className="suggestion-label">TRY ASKING</span>
          {examplePrompts.map((prompt) => (
            <button
              className="prompt-chip"
              key={prompt}
              type="button"
              disabled={isLoading}
              onClick={() => onQueryChange(prompt)}
            >
              {prompt}<span aria-hidden="true">↗</span>
            </button>
          ))}
        </div>
      </div>

      <form className="stylist-form" onSubmit={onSubmit}>
        <label className="input-label" htmlFor="style-query">WHAT ARE YOU GETTING DRESSED FOR?</label>
        <textarea
          id="style-query"
          value={query}
          onChange={(event) => onQueryChange(event.target.value)}
          placeholder="e.g. A smart casual look for a dinner date..."
          rows={3}
          maxLength={240}
          disabled={isLoading}
        />
        <div className="form-footer">
          <span className="privacy-note"><span aria-hidden="true">✳</span> Just a style conversation. No sign-up needed.</span>
          <button className="submit-button" type="submit" disabled={isLoading || !query.trim()}>
            {isLoading ? (
              <><span className="button-spinner" />Putting your edit together</>
            ) : (
              <>Find my look <span aria-hidden="true">↗</span></>
            )}
          </button>
        </div>
      </form>
    </section>
  );
}
