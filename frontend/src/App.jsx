import { Route, Routes } from 'react-router-dom'
import { SiteSettingsProvider } from './context/SiteSettingsContext'
import Navbar from './components/Navbar/Navbar'
import Footer from './components/Footer/Footer'
import BottomNav from './components/BottomNav/BottomNav'
import AdminLoginButton from './components/AdminLoginButton/AdminLoginButton'
import ScrollToTop from './components/ScrollToTop/ScrollToTop'
import Home from './pages/Home/Home'
import About from './pages/About/About'
import Portfolio from './pages/Portfolio/Portfolio'
import Blog from './pages/Blog/Blog'
import BlogPost from './pages/BlogPost/BlogPost'
import Contact from './pages/Contact/Contact'
import Login from './pages/Login/Login'
import NotFound from './pages/NotFound/NotFound'

export default function App() {
  return (
    <SiteSettingsProvider>
      <ScrollToTop />
      <Navbar />
      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/portfolio" element={<Portfolio />} />
          <Route path="/blog" element={<Blog />} />
          <Route path="/blog/:slug" element={<BlogPost />} />
          <Route path="/contact" element={<Contact />} />
          <Route path="/login" element={<Login />} />
          <Route path="*" element={<NotFound />} />
        </Routes>
      </main>
      <Footer />
      <BottomNav />
      <AdminLoginButton />
    </SiteSettingsProvider>
  )
}
