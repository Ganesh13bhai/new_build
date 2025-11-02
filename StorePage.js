import React, { useState, useEffect, useCallback } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useApp } from '../App';
import Sidebar from '../components/Sidebar';
import ProductGrid from '../components/ProductGrid';

// Debounce hook
function useDebounce(value, delay) {
  const [debouncedValue, setDebouncedValue] = useState(value);
  useEffect(() => {
    const handler = setTimeout(() => {
      setDebouncedValue(value);
    }, delay);
    return () => {
      clearTimeout(handler);
    };
  }, [value, delay]);
  return debouncedValue;
}

function StorePage() {
  const { searchTerm, setSearchTerm } = useApp();
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchParams] = useSearchParams();
  const mode = searchParams.get('mode') || 'retail';

  // Filters
  const [categories, setCategories] = useState([]);
  const [minPrice, setMinPrice] = useState('');
  const [maxPrice, setMaxPrice] = useState('');
  const debouncedSearchTerm = useDebounce(searchTerm, 500);

  // Fetch products
  const fetchProducts = useCallback(async () => {
    setLoading(true);
    const params = new URLSearchParams();
    if (debouncedSearchTerm) {
      params.append('search', debouncedSearchTerm);
    }
    if (minPrice) {
      params.append('min_price', minPrice);
    }
    if (maxPrice) {
      params.append('max_price', maxPrice);
    }
    categories.forEach(category => {
      params.append('category', category);
    });
    try {
      const response = await fetch(`http://localhost:8000/api/products?${params.toString()}`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
          // 'Authorization': `Bearer ${token}`
        },
      });
      if (!response.ok) {
        throw new Error('Failed to fetch products');
      }
      const data = await response.json();
      setProducts(data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  }, [debouncedSearchTerm, categories, minPrice, maxPrice]);

  useEffect(() => {
    fetchProducts();
  }, [fetchProducts]);

  const handleCategoryChange = (e) => {
    const { value, checked } = e.target;
    setCategories(prev =>
      checked ? [...prev, value] : prev.filter(c => c !== value)
    );
  };

  return (
    <div className="flex flex-col md:flex-row max-w-7xl mx-auto p-4 gap-6">
      <Sidebar
        searchTerm={searchTerm}
        onSearchChange={(e) => setSearchTerm(e.target.value)}
        onCategoryChange={handleCategoryChange}
        minPrice={minPrice}
        onMinPriceChange={(e) => setMinPrice(e.target.value)}
        maxPrice={maxPrice}
        onMaxPriceChange={(e) => setMaxPrice(e.target.value)}
      />
      <div className="flex-1">
        <h1 className="text-3xl font-bold text-gray-800 mb-6 capitalize">
          {mode} Cattle Feed Products
        </h1>
        <ProductGrid loading={loading} products={products} />
      </div>
    </div>
  );
}

export default StorePage;