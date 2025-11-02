import React from 'react';
import { Link } from 'react-router-dom';

function CancelPage() {
  return (
    <div className="max-w-md mx-auto text-center p-10 mt-20 bg-white shadow-lg rounded-lg">
      <h1 className="text-3xl font-bold text-red-500 mb-4">Payment Cancelled</h1>
      <p className="text-gray-700 mb-6">
        (Demo) Your payment was not completed. Your cart has been saved.
      </p>
      <Link 
        to="/cart" 
        className="bg-brand-green text-white font-bold py-3 px-6 rounded-lg"
      >
        Back to Cart
      </Link>
    </div>
  );
}
export default CancelPage;
