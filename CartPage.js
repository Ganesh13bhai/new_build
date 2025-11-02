
import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useApp } from '../App';

function CartPage() {
  const navigate = useNavigate();
  const { cart, loadingCart, removeFromCart, updateQuantity, clearCart, cartTotal } = useApp();
  const [error, setError] = useState('');
  const [checkoutLoading, setCheckoutLoading] = useState(false);

  const handleQuantityChange = (productId, newQuantity) => {
    setError('');
    try {
      updateQuantity(productId, newQuantity);
    } catch (err) {
      setError(err.message);
    }
  };

  const handleRemove = (productId) => {
    setError('');
    removeFromCart(productId);
  };

  const handleCheckout = () => {
    setCheckoutLoading(true);
    setError('');
    setTimeout(() => {
      clearCart();
      navigate('/success');
      // To test cancel flow, comment above and uncomment below:
      // navigate('/cancel');
    }, 2000);
  };

  if (loadingCart) {
    return <div className="text-center p-10">Loading cart...</div>;
  }

  if (!cart || cart.length === 0) {
    return (
      <div className="max-w-4xl mx-auto p-10 text-center">
        <h1 className="text-3xl font-bold mb-4">Your Cart is Empty</h1>
        <p className="text-gray-600 mb-6">Looks like you haven't added anything to your cart yet.</p>
        <Link to="/store" className="bg-brand-green text-white font-bold py-3 px-6 rounded-lg">
          Start Shopping
        </Link>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto p-4 md:p-8">
      <h1 className="text-3xl font-bold text-gray-800 mb-6">Your Shopping Cart</h1>
      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded-lg mb-4">
          {error}
        </div>
      )}
      <div className="bg-white shadow-lg rounded-lg">
        <div className="flex flex-col">
          {cart.map((item) => {
            const price = item.price_mode === 'wholesale' 
              ? item.wholesale_price 
              : item.price;
            const productId = item.id || item._id;
            return (
              <div key={productId} className="flex flex-col md:flex-row items-center p-4 border-b">
                <div className="w-full md:w-1/2 flex items-center mb-4 md:mb-0">
                  <div className="w-20 h-20 bg-gray-200 rounded-lg flex-shrink-0 mr-4">
                    {/* Image placeholder */}
                  </div>
                  <div>
                    <h3 className="font-bold text-gray-800">{item.name}</h3>
                    <p className="text-sm text-gray-500">{item.seller_name}</p>
                    <p className="text-sm text-gray-600">₹{price.toFixed(2)} {item.unit}</p>
                  </div>
                </div>
                <div className="w-full md:w-1/4 flex items-center justify-center mb-4 md:mb-0">
                  <button 
                    onClick={() => handleQuantityChange(productId, item.quantity - 1)}
                    className="bg-gray-200 text-gray-700 w-8 h-8 rounded-full font-bold"
                  >
                    -
                  </button>
                  <span className="mx-4 font-bold text-lg">{item.quantity}</span>
                  <button 
                    onClick={() => handleQuantityChange(productId, item.quantity + 1)}
                    className="bg-gray-200 text-gray-700 w-8 h-8 rounded-full font-bold"
                  >
                    +
                  </button>
                  <button
                    onClick={() => handleRemove(productId)}
                    className="ml-4 text-red-500 hover:underline text-sm"
                  >
                    Remove
                  </button>
                </div>
                <div className="w-full md:w-1/4 text-right">
                  <span className="font-bold text-lg">₹{(price * item.quantity).toFixed(2)}</span>
                </div>
              </div>
            )
          })}
        </div>
        <div className="p-6 bg-gray-50 rounded-b-lg flex flex-col md:flex-row justify-between items-center">
          <div className="mb-4 md:mb-0">
            <h3 className="text-xl font-bold">
              Subtotal: <span className="text-brand-green">₹{cartTotal.toFixed(2)}</span>
            </h3>
            <p className="text-gray-500">Taxes and shipping calculated at checkout.</p>
          </div>
          <button 
            onClick={handleCheckout}
            disabled={checkoutLoading}
            className="w-full md:w-auto bg-brand-green text-white font-bold py-3 px-8 rounded-lg text-lg disabled:opacity-50"
          >
            {checkoutLoading ? 'Processing...' : 'Proceed to Checkout'}
          </button>
        </div>
      </div>
    </div>
  );
}

export default CartPage;