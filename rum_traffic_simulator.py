#!/usr/bin/env python3
"""
Operational Traffic Simulator

Generates repeatable user-like traffic against the demo application so traces,
request metrics, and user journey concepts can be observed in an external
observability backend.
"""

import logging
import random
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


class VotingSimulator:
    def __init__(self, base_url="http://localhost:8080"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/91.0.4472.124 Safari/537.36"
            )
        })

    def simulate_user_session(self, user_id, num_interactions=3):
        logger.info("Starting session for user %s", user_id)

        try:
            response = self.session.get(self.base_url)
            if response.status_code != 200:
                logger.error("User %s: page load failed with status %s", user_id, response.status_code)
                return False

            for interaction in range(num_interactions):
                time.sleep(random.uniform(2, 5))

                vote_choice = "a" if (user_id + interaction) % 2 == 0 else "b"
                vote_name = "Option A" if vote_choice == "a" else "Option B"
                response = self.session.post(self.base_url, data={"vote": vote_choice})

                if response.status_code == 200:
                    logger.info(
                        "User %s: interaction %s submitted %s",
                        user_id,
                        interaction + 1,
                        vote_name,
                    )
                else:
                    logger.error(
                        "User %s: interaction %s failed with status %s",
                        user_id,
                        interaction + 1,
                        response.status_code,
                    )

            logger.info("User %s: session completed", user_id)
            return True

        except Exception as exc:
            logger.error("User %s: session failed: %s", user_id, exc)
            return False


def main():
    print("Operational Traffic Simulator")
    print("=" * 50)

    num_users = 25
    max_workers = 5
    interactions_per_user = 3
    simulator = VotingSimulator()

    try:
        response = requests.get("http://localhost:8080", timeout=5)
        if response.status_code != 200:
            logger.error("Cannot connect to the voting app at http://localhost:8080")
            return
        logger.info("Voting app is accessible")
    except Exception as exc:
        logger.error("Cannot connect to the voting app: %s", exc)
        return

    print(f"Starting simulation with {num_users} users")
    print(f"Using {max_workers} concurrent threads")
    print(f"{interactions_per_user} interactions per user")
    print("-" * 50)

    start_time = time.time()
    successful_sessions = 0
    failed_sessions = 0

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_user = {
            executor.submit(simulator.simulate_user_session, user_id, interactions_per_user): user_id
            for user_id in range(1, num_users + 1)
        }

        for future in as_completed(future_to_user):
            user_id = future_to_user[future]
            try:
                if future.result():
                    successful_sessions += 1
                else:
                    failed_sessions += 1
            except Exception as exc:
                logger.error("User %s: unexpected error: %s", user_id, exc)
                failed_sessions += 1

    duration = time.time() - start_time

    print("\n" + "=" * 50)
    print("SIMULATION RESULTS")
    print("=" * 50)
    print(f"Total duration: {duration:.2f} seconds")
    print(f"Total users simulated: {num_users}")
    print(f"Successful sessions: {successful_sessions}")
    print(f"Failed sessions: {failed_sessions}")
    print(f"Success rate: {(successful_sessions / num_users) * 100:.1f}%")
    print(f"Total interactions: {successful_sessions * interactions_per_user}")


if __name__ == "__main__":
    main()
