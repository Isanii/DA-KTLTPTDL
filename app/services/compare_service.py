from app.models.product import Product
from app.models.benchmark import Benchmark
from app.models.product_spec import ProductSpec
from typing import List, Dict, Any

class CompareService:
    def prepare_comparison_data(self, products: List[Product]) -> Dict[str, Any]:
        """
        Prepare data for product comparison.
        Returns structured data for rendering comparison table/charts.
        """
        if not products:
            return {
                'products': [],
                'specs': {},
                'benchmarks': {},
                'price_comparison': {}
            }

        # Get all specifications for these products
        product_ids = [p.product_id for p in products]

        # Fetch specifications
        specs_query = ProductSpec.query.filter(
            ProductSpec.product_id.in_(product_ids)
        ).all() if product_ids else []

        # Organize specs by product
        specs_by_product = {}
        for spec in specs_query:
            if spec.product_id not in specs_by_product:
                specs_by_product[spec.product_id] = {}
            specs_by_product[spec.product_id][spec.spec_key] = spec.spec_value

        # Fetch benchmarks
        benchmarks_query = Benchmark.query.filter(
            Benchmark.product_id.in_(product_ids)
        ).all() if product_ids else []

        # Organize benchmarks by product
        benchmarks_by_product = {}
        for benchmark in benchmarks_query:
            benchmarks_by_product[benchmark.product_id] = {
                'benchmark_score': benchmark.benchmark_score,
                'fps_1080p': benchmark.fps_1080p,
                'fps_1440p': benchmark.fps_1440p,
                'fps_4k': benchmark.fps_4k
            }

        # Collect all unique spec keys across products
        all_spec_keys = set()
        for specs in specs_by_product.values():
            all_spec_keys.update(specs.keys())

        # Prepare price comparison
        price_comparison = {}
        for product in products:
            price_comparison[product.product_id] = {
                'current_price': product.current_price,
                'compare_price': product.compare_price,
                'currency': product.currency or 'USD',
                'available': product.available
            }

        return {
            'products': products,
            'specs': specs_by_product,
            'benchmarks': benchmarks_by_product,
            'price_comparison': price_comparison,
            'all_spec_keys': sorted(all_spec_keys)
        }

    def get_comparison_summary(self, products: List[Product]) -> Dict[str, Any]:
        """
        Get a summary comparison of products (best value, highest performance, etc.)
        """
        if not products:
            return {}

        # Find best value (performance/price ratio)
        best_value = None
        highest_performance = None
        lowest_price = None

        for product in products:
            # Skip if no price or benchmark data
            if not product.current_price or product.current_price <= 0:
                continue

            benchmark = getattr(product, 'benchmark', None)
            if not benchmark:
                continue

            # Performance per dollar
            value_score = benchmark.benchmark_score / product.current_price if product.current_price > 0 else 0

            if best_value is None or value_score > best_value['value_score']:
                best_value = {
                    'product': product,
                    'value_score': value_score,
                    'performance_score': benchmark.benchmark_score
                }

            if highest_performance is None or benchmark.benchmark_score > highest_performance['performance_score']:
                highest_performance = {
                    'product': product,
                    'performance_score': benchmark.benchmark_score
                }

            if lowest_price is None or product.current_price < lowest_price['price']:
                lowest_price = {
                    'product': product,
                    'price': product.current_price
                }

        return {
            'best_value': best_value,
            'highest_performance': highest_performance,
            'lowest_price': lowest_price
        }