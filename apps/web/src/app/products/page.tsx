export default function ProductsPage() {
  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="mx-auto max-w-7xl">
        <h1 className="text-3xl font-bold mb-8">Products</h1>
        
        <div className="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-4 gap-6">
          {/* Placeholder - will be populated from API */}
          <div className="rounded-lg bg-white p-6 shadow text-center">
            <div className="h-48 bg-gray-200 rounded mb-4 flex items-center justify-center">
              <span className="text-gray-400">No products yet</span>
            </div>
            <p className="text-gray-600">Connect to Product Service API</p>
          </div>
        </div>
      </div>
    </div>
  );
}

