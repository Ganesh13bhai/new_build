
import React from 'react';
import { useSearchParams, useNavigate } from 'react-router-dom';
import { useApp } from '../App';

function ProductCard({ product }) {
  const [searchParams] = useSearchParams();
  const mode = searchParams.get('mode') || 'retail';
  const { addToCart } = useApp(); 
  const navigate = useNavigate();

  const priceToShow = (mode === 'wholesale') ? product.wholesale_price : product.price;

  const handleButtonAction = () => {
    if (mode === 'retail') {
      addToCart(product, 1, mode); 
    } else {
      const productId = product.id || product._id;
      navigate(`/negotiate/${productId}?mode=wholesale`);
    }
  };

  return (
    <div className="bg-white border border-gray-200 rounded-lg shadow-lg overflow-hidden flex flex-col hover:shadow-xl transition-shadow">
        {/* --- Product Image --- */}
        <div className="h-56 w-full bg-gray-100">
          <img 
            src={product.image_url || 'https://placehold.co/600x400/EEE/333?text=No+Image'} 
            alt={product.name}
            className="w-full h-full object-cover"
          />
        </div>
      <div className="p-5 flex flex-col flex-1">
        <h3 className="text-xl font-bold text-gray-900 mb-2 truncate" title={product.name}>
          {product.name}
        </h3>
        {/* ... (price section) ... */}
        <p className="text-gray-600 text-sm mb-4 flex-1">
          {product.description}
        </p>
        <div className="border-t pt-4 mt-auto">
           <p className="text-sm text-gray-500 mb-4">
            Sold by: <span className="font-medium text-gray-700">{product.seller_name}</span>
           </p>
           <button 
             onClick={handleButtonAction}
             className={`w-full text-white font-bold py-3 px-4 rounded-lg transition duration-300 ${
               mode === 'wholesale' 
                 ? 'bg-brand-orange hover:bg-orange-600' 
                 : 'bg-brand-green hover:bg-green-600'
             } disabled:opacity-50`}
           >
            {mode === 'wholesale' ? 'Contact Seller' : '🛒 Add to Cart'}
           </button>
        </div>
      </div>
    </div>
  );
}

export default ProductCard;