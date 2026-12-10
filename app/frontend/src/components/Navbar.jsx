
function Navbar() {
  return (
    <header className="navbar">
      <a href="#" className="navbar-logo">
        <div className="brand-icon">
          <svg viewBox="0 0 40 40" fill="none">
            <path
              d="M20 3L34 9V19C34 28 28 34 20 38C12 34 6 28 6 19V9L20 3Z"
              stroke="currentColor"
              strokeWidth="2.5"
              strokeLinejoin="round"
            />
            <path
              d="M14 20L18 24L27 15"
              stroke="currentColor"
              strokeWidth="2.5"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
          </svg>
        </div>
        <span>Judi<span className="brand-highlight">Guard</span></span>
      </a>

      <nav className="navbar-menu">
        <a href="#" className="nav-active">Beranda</a>
        <a href="#about">Tentang</a>
        <a href="#help">Bantuan</a>
      </nav>
    </header>
  );
}

export default Navbar;
