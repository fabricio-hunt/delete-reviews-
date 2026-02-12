import requests
import json
import os
from typing import List, Dict
from dotenv import load_dotenv

# Carrega variáveis do arquivo .env
load_dotenv()

class VtexReviewDeleter:
    def __init__(self, store_url: str, cookies: Dict[str, str], headers: Dict[str, str] = None):
        self.store_url = store_url.rstrip('/')
        self.session = requests.Session()
        self.session.cookies.update(cookies)
        
        default_headers = {
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'pt-BR,pt;q=0.9',
            'Content-Type': 'application/json',
            'Origin': store_url,
            'Referer': f'{store_url}/',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'REST-Range': 'resources=0-50'
        }
        
        if headers:
            default_headers.update(headers)
        
        self.session.headers.update(default_headers)
    
    def get_reviews_by_product(self, product_id: str) -> List[Dict]:
        url = f"{self.store_url}/api/reviews-and-ratings/api/review"
        params = {'product_id': product_id}
        
        try:
            response = self.session.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            if isinstance(data, dict) and 'data' in data:
                return data['data']
            elif isinstance(data, list):
                return data
            else:
                return []
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Erro ao buscar reviews do produto {product_id}: {e}")
            return []
    
    def find_reviews_by_reviewer(self, product_id: str, reviewer_name: str) -> List[Dict]:
        all_reviews = self.get_reviews_by_product(product_id)
        reviewer_reviews = []
        
        for review in all_reviews:
            if review.get('reviewerName', '').upper() == reviewer_name.upper():
                reviewer_reviews.append(review)
        
        return reviewer_reviews
    
    def delete_review(self, review_id: str) -> bool:
        url = f"{self.store_url}/api/reviews-and-ratings/api/review/{review_id}"
        
        try:
            response = self.session.delete(url)
            response.raise_for_status()
            return True
        except requests.exceptions.RequestException as e:
            print(f"❌ Erro ao deletar review {review_id}: {e}")
            if hasattr(response, 'text'):
                print(f"   Resposta: {response.text}")
            return False
    
    def delete_reviews_bulk(self, product_ids: List[str], reviewer_name: str) -> Dict[str, int]:
        stats = {
            'total_found': 0,
            'total_deleted': 0,
            'total_failed': 0,
            'products_processed': 0
        }
        
        print(f"\n🔍 Buscando reviews de '{reviewer_name}'...\n")
        
        for product_id in product_ids:
            print(f"📦 Produto ID: {product_id}")
            stats['products_processed'] += 1
            
            reviews = self.find_reviews_by_reviewer(product_id, reviewer_name)
            
            if not reviews:
                print(f"   ℹ️  Nenhuma review encontrada")
                continue
            
            stats['total_found'] += len(reviews)
            print(f"   ✓ Encontradas {len(reviews)} review(s)")
            
            for review in reviews:
                review_id = review.get('id')
                review_title = review.get('title', 'Sem título')
                
                if review_id:
                    print(f"   🗑️  Deletando: '{review_title}' (ID: {review_id})")
                    
                    if self.delete_review(review_id):
                        stats['total_deleted'] += 1
                        print(f"   ✅ Deletado com sucesso!")
                    else:
                        stats['total_failed'] += 1
                        print(f"   ❌ Falha ao deletar")
                else:
                    print(f"   ⚠️  Review sem ID, pulando...")
                    stats['total_failed'] += 1
            
            print()
        
        return stats


def main():
    # Carrega configurações do .env
    STORE_URL = os.getenv('STORE_URL', 'https://bemol.myvtex.com')
    REVIEWER_NAME = os.getenv('REVIEWER_NAME', 'HYTALLO MONTENEGRO GUIMAS')
    VTEX_TOKEN = os.getenv('VTEX_TOKEN')
    
    PRODUCT_IDS = [
        "12008", "17310", "11928", "29054", "6157",
        "29579", "31022", "4087", "38601", "371",
        "2740", "25143"
    ]
    
    # Validação
    if not VTEX_TOKEN:
        print("❌ ERRO: VTEX_TOKEN não encontrado no arquivo .env")
        print("\nPor favor, crie um arquivo .env com:")
        print("VTEX_TOKEN=seu_token_aqui")
        print("STORE_URL=https://bemol.myvtex.com")
        print("REVIEWER_NAME=HYTALLO MONTENEGRO GUIMAS")
        return
    
    COOKIES = {
        'VtexIdclientAutCookie': VTEX_TOKEN,
    }
    
    HEADERS = {
        'REST-Range': 'resources=0-50',
    }
    
    print("✅ Credenciais carregadas do .env")
    
    deleter = VtexReviewDeleter(STORE_URL, COOKIES, HEADERS)
    
    print("=" * 60)
    print("🚀 VTEX Review Deleter")
    print("=" * 60)
    print(f"Loja: {STORE_URL}")
    print(f"Cliente: {REVIEWER_NAME}")
    print(f"Produtos: {len(PRODUCT_IDS)}")
    print("=" * 60)
    
    stats = deleter.delete_reviews_bulk(PRODUCT_IDS, REVIEWER_NAME)
    
    print("=" * 60)
    print("📊 RELATÓRIO FINAL")
    print("=" * 60)
    print(f"Produtos processados: {stats['products_processed']}")
    print(f"Reviews encontradas: {stats['total_found']}")
    print(f"Reviews deletadas: {stats['total_deleted']} ✅")
    print(f"Falhas: {stats['total_failed']} ❌")
    print("=" * 60)
    
    if stats['total_deleted'] > 0:
        print("\n✅ Operação concluída!")
    elif stats['total_found'] == 0:
        print("\nℹ️  Nenhuma review encontrada.")
    else:
        print("\n⚠️  Algumas reviews não foram deletadas.")


if __name__ == "__main__":
    main()