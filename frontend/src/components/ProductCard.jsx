import React from "react";

export default function ProductCard({ item, index }) {
  return (
    <article
      className="product-card"
      style={{ "--card-index": index }}
    >
      <div className="product-image-wrap">
        <img
          className="product-image"
          src={item.image}
          alt={item.alt}
          loading="lazy"
        />
        <span className="product-role">{item.role}</span>
      </div>
      <div className="product-details">
        <span className="product-category">{item.category}</span>
        <h3>{item.name}</h3>
        <div className="product-meta">
          <span>{item.brand}</span>
          <span>₹{item.price.toLocaleString("en-IN")}</span>
        </div>
      </div>
    </article>
  );
}
