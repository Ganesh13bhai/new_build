
import React, { useState, createContext, useContext, useEffect, useCallback, useMemo } from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { jwtDecode } from 'jwt-decode';
import './App.css'; 

// Import our pages
import LoginPage from './pages/LoginPage';
import ModeSelectionPage from './pages/ModeSelectionPage';
import StorePage from './pages/StorePage';
import CartPage from './pages/CartPage';
import Header from './components/Header';
import NegotiationPage from './pages/NegotiationPage';
import SuccessPage from './pages/SuccessPage';
import CancelPage from './pages/CancelPage';

// 1. Create Context
const AppContext = createContext();

// 2. Create custom hook
export const useApp = () => {
  return useContext(AppContext);
};

// 3. Create provider component
const AppProvider = ({ children }) => {
  const [token, setToken] = useState(localStorage.getItem('accessToken'));
  const [user, setUser] = useState(null);

  // --- NEW: FRONTEND CART STATE ---
  const [cart, setCart] = useState(() => {
    try {
      const localCart = localStorage.getItem('bep_cart');
      return localCart ? JSON.parse(localCart) : [];
    } catch (error) {
      console.error("Failed to parse cart from localStorage", error);
      return [];
    }
  });

  useEffect(() => {
    localStorage.setItem('bep_cart', JSON.stringify(cart));
  }, [cart]);

  // --- NEW: Global Search & Voice State ---
  const [searchTerm, setSearchTerm] = useState('');
  const [isListening, setIsListening] = useState(false);

  // SpeechRecognition API
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  const recognition = SpeechRecognition ? new SpeechRecognition() : null;
  if (recognition) {
    recognition.continuous = false;
    recognition.lang = 'en-IN';
    recognition.interimResults = false;
  }

  const handleVoiceSearch = useCallback(() => {
    if (!recognition) {
      alert("Sorry, your browser doesn't support voice search.");
      return;
    }
    if (isListening) {
      recognition.stop();
      setIsListening(false);
      return;
    }
    setIsListening(true);
    recognition.start();
    recognition.onresult = (event) => {
      const transcript = event.results[0][0].transcript;
      setSearchTerm(transcript);
      setIsListening(false);
    };
    recognition.onerror = (event) => {
      console.error("Speech recognition error", event.error);
      setIsListening(false);
    };
    recognition.onend = () => {
      setIsListening(false);
    };
  }, [isListening]);

  // --- Auth Functions ---
  const login = (newToken) => {
    const decodedUser = jwtDecode(newToken);
    localStorage.setItem('accessToken', newToken);
    setToken(newToken);
    setUser(decodedUser);
  };

  const logout = () => {
    localStorage.removeItem('accessToken');
    setToken(null);
    setUser(null);
    setCart([]); 
  };

  // --- NEW: FRONTEND CART FUNCTIONS ---
  const addToCart = useCallback((product, quantity, mode) => {
    setCart(prevCart => {
      const productId = product.id || product._id;
      const existingItem = prevCart.find(item => (item.id || item._id) === productId);
      if (existingItem) {
        return prevCart.map(item =>
          (item.id || item._id) === productId
            ? { ...item, quantity: item.quantity + quantity }
            : item
        );
      } else {
        return [...prevCart, { ...product, quantity: quantity, price_mode: mode }];
      }
    });
  }, []);

  const removeFromCart = useCallback((productId) => {
    setCart(prevCart => prevCart.filter(item => (item.id || item._id) !== productId));
  }, []);

  const updateQuantity = useCallback((productId, newQuantity) => {
    if (newQuantity < 1) {
      removeFromCart(productId);
      return;
    }
    setCart(prevCart =>
      prevCart.map(item =>
        (item.id || item._id) === productId
          ? { ...item, quantity: newQuantity }
          : item
      )
    );
  }, [removeFromCart]);

  const clearCart = useCallback(() => {
    setCart([]);
  }, []);

  // --- NEW: DERIVED CART TOTALS ---
  const { cartCount, cartTotal } = useMemo(() => {
    let count = 0;
    let total = 0;
    for (const item of cart) {
      const price = item.price_mode === 'wholesale' 
        ? item.wholesale_price 
        : item.price;
      count += item.quantity;
      total += price * item.quantity;
    }
    return { cartCount: count, cartTotal: total };
  }, [cart]);

  useEffect(() => {
    if (token) {
      try {
        const decodedUser = jwtDecode(token);
        setUser(decodedUser);
      } catch (error) {
        console.error("Invalid token, logging out.", error);
        logout();
      }
    }
  }, [token]);

  const value = {
    token,
    user,
    isLoggedIn: !!token,
    login,
    logout,
    cart,
    loadingCart: false,
    addToCart,
    removeFromCart,
    updateQuantity,
    clearCart,
    cartCount,
    cartTotal,
    searchTerm,
    setSearchTerm,
    isListening,
    handleVoiceSearch
  };

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
};

const ProtectedRoute = ({ children }) => {
  const { isLoggedIn } = useApp();
  if (!isLoggedIn) {
    return <Navigate to="/" replace />;
  }
  return children;
};

function App() {
  return (
    <AppProvider>
      <BrowserRouter>
        <AppContent />
      </BrowserRouter>
    </AppProvider>
  );
}

function AppContent() {
  const { isLoggedIn } = useApp();
  return (
    <div className="bg-gray-50 min-h-screen">
      {isLoggedIn && <Header />}
      <main className={isLoggedIn ? "pt-[68px]" : ""}>
        <Routes>
          <Route 
            path="/" 
            element={!isLoggedIn ? <LoginPage /> : <Navigate to="/mode" replace />} 
          />
          <Route path="/mode" element={<ProtectedRoute><ModeSelectionPage /></ProtectedRoute>} />
          <Route path="/store" element={<ProtectedRoute><StorePage /></ProtectedRoute>} />
          <Route path="/cart" element={<ProtectedRoute><CartPage /></ProtectedRoute>} />
          <Route 
            path="/negotiate/:productId" 
            element={<ProtectedRoute><NegotiationPage /></ProtectedRoute>} 
          />
          <Route path="/success" element={<ProtectedRoute><SuccessPage /></ProtectedRoute>} />
          <Route path="/cancel" element={<ProtectedRoute><CancelPage /></ProtectedRoute>} />
        </Routes>
      </main>
    </div>
  );
}

export default App;