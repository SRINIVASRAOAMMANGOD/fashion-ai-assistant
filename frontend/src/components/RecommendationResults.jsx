import React from "react";
import ProductCard from "./ProductCard.jsx";

export default function RecommendationResults({ recommendation, onReset }) {
  if (!recommendation) return null;

  const total = recommendation.items.reduce((sum, item) => sum + item.price, 0);

  return (
    <section className="results-section" id="edit" aria-labelledby="results-title" aria-live="polite">
      <div className="results-heading">
        <div>
          <span className="eyebrow"><span className="status-dot" /> {recommendation.note}</span>
          <h2 id="results-title">{recommendation.theme}</h2>
          <p className="results-subtitle">{recommendation.explanation}</p>
        </div>
        <button className="text-button" type="button" onClick={onReset}>
          Start a new edit <span aria-hidden="true">↗</span>
        </button>
      </div>

      <div className="look-summary">
        <div className="summary-item">
          <span className="summary-label">THE OCCASION</span>
          <span>{recommendation.occasion}</span>
        </div>
        <div className="summary-item">
          <span className="summary-label">THE PALETTE</span>
          <span>{recommendation.palette}</span>
        </div>
        <div className="summary-item">
          <span className="summary-label">CURATED TOTAL</span>
          <span>₹{total.toLocaleString("en-IN")}</span>
        </div>
      </div>

      <div className="product-grid">
        {recommendation.items.map((item, index) => (
          <ProductCard key={`${recommendation.id}-${item.name}`} item={item} index={index} />
        ))}
      </div>

      <div className="mock-disclaimer">
        <span className="disclaimer-star" aria-hidden="true">✳</span>
        <p><strong>A note on this edit</strong><br />This is a demo recommendation from curated sample looks, not a live AI result. Product prices and availability may be outdated; check the retailer for current details.</p>
      </div>
    </section>
  );
}
