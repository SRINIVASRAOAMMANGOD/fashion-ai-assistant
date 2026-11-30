import React, { useState } from "react";

export default function SiteHeader() {
  const [menuOpen, setMenuOpen] = useState(false);

  const closeMenu = () => setMenuOpen(false);

  return (
    <header className="site-header">
      <a className="wordmark" href="#home" aria-label="StyleSense home" onClick={closeMenu}>
        <span className="wordmark-mark" aria-hidden="true">S</span>
        <span>STYLE<span className="wordmark-light">SENSE</span></span>
      </a>

      <button
        className="menu-toggle"
        type="button"
        aria-label={menuOpen ? "Close navigation" : "Open navigation"}
        aria-expanded={menuOpen}
        onClick={() => setMenuOpen((open) => !open)}
      >
        <span />
        <span />
      </button>

      <nav className={`main-nav${menuOpen ? " is-open" : ""}`} aria-label="Main navigation">
        <a href="#how-it-works" onClick={closeMenu}>The approach</a>
        <a href="#stylist" onClick={closeMenu}>Your stylist</a>
        <a href="#edit" onClick={closeMenu}>The edit</a>
      </nav>

      <a className="header-cta" href="#stylist" onClick={closeMenu}>
        Find your look <span aria-hidden="true">↗</span>
      </a>
    </header>
  );
}
