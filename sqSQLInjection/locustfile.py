import os
import random
import uuid
from locust import HttpUser, task, between

# Read configured hidden login route (matches app default or environment)
LOGIN_ROUTE = os.environ.get('LOGIN_ROUTE', '/supersecret1337xhackerpath').strip()

class CyberVaultParticipant(HttpUser):
    """
    Simulates an individual CTF participant interacting with CyberVault: The Broken Archive.
    Each user maintains their own isolated session cookie jar and participant token.
    Pacing represents a realistic college student investigating, testing, and solving the challenge.
    """
    # Realistic participant pacing: students read logs, think, formulate payloads, and review responses
    wait_time = between(1.5, 4.0)

    def on_start(self):
        # Assign a unique participant token simulating distinct college participant stations / IPs
        self.participant_id = f"participant_{uuid.uuid4().hex[:12]}"
        self.client.headers.update({
            "X-Participant-Token": self.participant_id,
            "User-Agent": f"CyberVaultCTFParticipant/{self.participant_id}"
        })
        # Participant arrives at landing page
        with self.client.get("/", catch_response=True, name="/") as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Landing page returned HTTP {response.status_code}")

    @task(4)
    def view_investigation_logs(self):
        """Simulates participant reading audit logs and filtering clues for hidden route."""
        query = random.choice(["", "ROUTER_INIT", "GATEWAY_PROXY", "DEBUG_DISPATCH", "AUTH_DAEMON", "supersecret", "hacker"])
        url = f"/investigate?q={query}" if query else "/investigate"
        with self.client.get(url, catch_response=True, name="/investigate") as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Investigation query failed: HTTP {response.status_code}")

    @task(2)
    def attempt_normal_login(self):
        """Simulates logging in with legitimate guest credentials found in the mission brief."""
        with self.client.post(LOGIN_ROUTE, data={
            "username": "guest_viewer",
            "password": "guest_pass_2026"
        }, catch_response=True, name=f"{LOGIN_ROUTE} [normal]") as response:
            # Normal login redirects (302) to /vault
            if response.status_code in (200, 302):
                response.success()
            else:
                response.failure(f"Normal login returned HTTP {response.status_code}")

    @task(2)
    def attempt_invalid_login(self):
        """Simulates participant guessing passwords or trying incorrect credentials."""
        with self.client.post(LOGIN_ROUTE, data={
            "username": f"user_{random.randint(100, 999)}",
            "password": "wrong_password"
        }, catch_response=True, name=f"{LOGIN_ROUTE} [invalid]") as response:
            # Invalid credentials returns 200 with error message
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Invalid login returned HTTP {response.status_code}")

    @task(3)
    def execute_sqli_challenge_bypass(self):
        """Simulates executing SQL injection bypass and capturing the flag in the vault."""
        # Step 1: Submit tautology injection payload to the hidden login gateway
        with self.client.post(LOGIN_ROUTE, data={
            "username": "' OR '1'='1' --",
            "password": "any"
        }, catch_response=True, name=f"{LOGIN_ROUTE} [sqli bypass]") as response:
            if response.status_code in (200, 302):
                response.success()
            else:
                response.failure(f"SQLi bypass POST returned HTTP {response.status_code}")

        # Step 2: Access vault and verify challenge solved & flag visible
        with self.client.get("/vault", catch_response=True, name="/vault [flag access]") as response:
            if response.status_code == 200 and "CTF{" in response.text:
                response.success()
            elif response.status_code == 200:
                response.failure("Flag token was not visible in vault after bypass")
            else:
                response.failure(f"Vault access returned HTTP {response.status_code}")

    @task(2)
    def test_repair_api(self):
        """Simulates testing educational dual repair API to understand the fix."""
        payload = random.choice([
            {"username": "' OR '1'='1' --", "password": "test"},
            {"username": "sysadmin_vault' --", "password": "test"},
            {"username": "guest_viewer", "password": "guest_pass_2026"}
        ])
        with self.client.post("/api/repair/test", json=payload, catch_response=True, name="/api/repair/test") as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Repair test API returned HTTP {response.status_code}")

