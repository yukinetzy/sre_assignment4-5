#!/usr/bin/env python3
"""
Load Simulation Script for SRE Assignment 6
Simulates concurrent requests to test system capacity
"""

import asyncio
import aiohttp
import time
import sys
from concurrent.futures import ThreadPoolExecutor

SERVICES = {
    'auth': 'http://localhost:8001/login',
    'product': 'http://localhost:8002/products',
    'user': 'http://localhost:8003/profile',
    'chat': 'http://localhost:8005/chat',
    'order': 'http://localhost:8004/orders'
}

async def make_request(session, url, service_name):
    start_time = time.time()
    try:
        async with session.get(url) as response:
            await response.text()
            return service_name, response.status, time.time() - start_time
    except Exception as e:
        return service_name, 'error', time.time() - start_time

async def simulate_load(service_name, url, num_requests=100, concurrency=10):
    print(f"Simulating load on {service_name}: {num_requests} requests, {concurrency} concurrent")

    async with aiohttp.ClientSession() as session:
        tasks = []
        for _ in range(num_requests):
            tasks.append(make_request(session, url, service_name))

        results = []
        semaphore = asyncio.Semaphore(concurrency)

        async def limited_request(task):
            async with semaphore:
                return await task

        start_time = time.time()
        limited_tasks = [limited_request(task) for task in tasks]
        results = await asyncio.gather(*limited_tasks, return_exceptions=True)
        total_time = time.time() - start_time

        success_count = sum(1 for r in results if isinstance(r, tuple) and r[1] == 200)
        error_count = len(results) - success_count

        print(f"{service_name}: {success_count}/{num_requests} successful, {error_count} errors")
        print(f"Total time: {total_time:.2f} s")
        print(f"Average response time: {total_time / num_requests:.2f} s")

def main():
    if len(sys.argv) > 1:
        service = sys.argv[1]
        if service in SERVICES:
            asyncio.run(simulate_load(service, SERVICES[service]))
        else:
            print(f"Available services: {', '.join(SERVICES.keys())}")
    else:
        print("Running load simulation on all services...")
        for service, url in SERVICES.items():
            asyncio.run(simulate_load(service, url, num_requests=50, concurrency=5))
            time.sleep(2) 

if __name__ == "__main__":
    main()