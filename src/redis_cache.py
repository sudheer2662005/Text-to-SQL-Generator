
import redis
import hashlib


# Connect to local Memurai (Redis-compatible server)
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True,
    socket_connect_timeout=2,
    socket_timeout=2
)


# Generate a unique key for each question and schema
def make_cache_key(question, schema):

    raw_data = f"{question.strip().lower()}::{schema}"

    hashed_data = hashlib.sha256(
        raw_data.encode("utf-8")
    ).hexdigest()

    return f"text2sql:{hashed_data}"


# Retrieve cached SQL
def get_cached_sql(question, schema):

    try:
        key = make_cache_key(question, schema)
        return redis_client.get(key)

    except redis.exceptions.RedisError:
        print("Redis unavailable. Using Gemini instead.")
        return None


# Save generated SQL
def save_cached_sql(question, schema, sql_query):

    try:
        key = make_cache_key(question, schema)

        # Cache for one hour (3600 seconds)
        redis_client.setex(
            key,
            3600,
            sql_query
        )

        return True

    except redis.exceptions.RedisError:
        print("Could not save SQL in Redis.")
        return False


# Test Redis connection
if __name__ == "__main__":

    try:
        print("Redis connection:", redis_client.ping())
        print("Redis cache module is working.")

    except redis.exceptions.RedisError as error:
        print("Redis connection failed:", error)
