import React, { useState } from "react";
import SiteHeader from "@/components/SiteHeader.jsx";
import StylistForm from "@/components/StylistForm.jsx";
import RecommendationResults from "@/components/RecommendationResults.jsx";
import { getRecommendation } from "@/services/recommendationService.js";

const heroImage =
  "https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=1400&q=85";

export default function HomePage() {
  const [query, setQuery] = useState("");
  const [recommendation, setRecommendation] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (event) => {
    event.preventDefault();
    if (!query.trim() || isLoading) return;

    setIsLoading(true);
    setError("");
    setRecommendation(null);

    try {
      const result = await getRecommendation(query);
      setRecommendation(result);
    } catch (requestError) {
      setError(requestError.message || "We couldn’t make that edit. Please try again.");
    } finally {
      setIsLoading(false);
    }
  };

  const reset = () => {
    setQuery("");
    setRecommendation(null);
    setError("");
    setIsLoading(false);
    document.getElementById("stylist")?.scrollIntoView({ behavior: "smooth" });
  };

  return (
    <div id="home">
      <SiteHeader />
      <main>
        <section className="hero-section" aria-labelledby="hero-title">
          <div className="hero-copy">
            <span className="eyebrow"><span className="status-dot" /> STYLE, WITH A LITTLE MORE INTENTION</span>
            <h1 id="hero-title">Getting dressed,<br /><em>thoughtfully.</em></h1>
            <p className="hero-description">
              A considered outfit for wherever the day takes you. Tell us the plan; we’ll find the feeling.
            </p>
            <a className="hero-link" href="#stylist">
              Meet your style desk <span aria-hidden="true">↓</span>
            </a>
            <div className="hero-footnote">
              <span className="hero-footnote-line" />
              <span>GOOD STYLE IS PERSONAL.<br />GETTING THERE CAN BE SIMPLE.</span>
            </div>
          </div>
          <div className="hero-visual">
            <img src={heroImage} alt="Friends exploring expressive street style together" />
            <div className="hero-image-wash" />
            <div className="hero-note">
              <span className="hero-note-mark" aria-hidden="true">✳</span>
              <span>YOUR DAY,<br /><strong>YOUR KIND OF STYLE.</strong></span>
            </div>
            <span className="hero-image-caption">A MORE PERSONAL WAY TO GET DRESSED — VOL. 01</span>
          </div>
          <span className="hero-index" aria-hidden="true">01 / 03</span>
        </section>

        <section className="approach-strip" id="how-it-works" aria-label="How StyleSense works">
          <span>NO TRENDS TO CHASE</span><i />
          <span>NO RULES TO FOLLOW</span><i />
          <span>JUST A LOOK THAT FEELS LIKE YOU</span><i />
          <span>GOOD STYLE IS PERSONAL</span>
        </section>

        <StylistForm
          query={query}
          onQueryChange={setQuery}
          onSubmit={handleSubmit}
          isLoading={isLoading}
        />

        {error && (
          <div className="error-state" role="alert">
            <span aria-hidden="true">!</span>
            <p>{error}</p>
            <button type="button" onClick={() => setError("")}>Dismiss</button>
          </div>
        )}

        {isLoading && (
          <div className="loading-state" role="status" aria-live="polite">
            <span className="loading-orbit" aria-hidden="true">✳</span>
            <p>Gathering a few good ideas<span className="loading-ellipsis">...</span></p>
            <span>YOUR EDIT IS TAKING SHAPE</span>
          </div>
        )}

        {!recommendation && !isLoading && !error && (
          <section className="empty-state" aria-label="No recommendation yet">
            <div className="empty-illustration" aria-hidden="true">
              <span className="empty-sun" />
              <span className="empty-line empty-line-one" />
              <span className="empty-line empty-line-two" />
              <span className="empty-spark">✳</span>
            </div>
            <span className="eyebrow">A LITTLE SPACE FOR POSSIBILITY</span>
            <h2>Your next favourite<br /><em>look starts here.</em></h2>
            <p>Share the occasion, the mood, or simply what you feel like wearing. We’ll take it from there.</p>
            <a href="#stylist">Tell us what’s on <span aria-hidden="true">↗</span></a>
          </section>
        )}

        <RecommendationResults recommendation={recommendation} onReset={reset} />

        <footer className="site-footer">
          <a className="wordmark footer-wordmark" href="#home">
            <span className="wordmark-mark" aria-hidden="true">S</span>
            <span>STYLE<span className="wordmark-light">SENSE</span></span>
          </a>
          <span>MADE FOR YOUR EVERYDAY, AND EVERYTHING ELSE.</span>
          <a href="#home">BACK TO TOP ↑</a>
        </footer>
      </main>
    </div>
  );
}
