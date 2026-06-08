import re
import tldextract

def extract_features(url):
    features = {}
    features['url_length'] = len(url)
    features['num_dots'] = url.count('.')
    features['num_hyphens'] = url.count('-')
    features['num_slashes'] = url.count('/')
    features['num_at'] = url.count('@')
    features['num_question'] = url.count('?')
    features['num_equal'] = url.count('=')
    features['has_https'] = 1 if url.startswith('https') else 0
    features['has_ip'] = 1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0
    ext = tldextract.extract(url)
    features['domain_length'] = len(ext.domain)
    features['has_subdomain'] = 1 if ext.subdomain else 0
    suspicious_words = ['login','verify','secure','account','update','bank','free','click']
    features['has_suspicious_word'] = 1 if any(w in url.lower() for w in suspicious_words) else 0
    return features
