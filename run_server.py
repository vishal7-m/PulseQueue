import os
import sys
from backend.api import create_app

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print("================================================================", flush=True)
    print("   PulseQueue • Distributed Job Scheduler & Concurrency Engine", flush=True)
    print(f"   Console Interface running at: http://localhost:{port}", flush=True)
    print(f"   REST API running at:         http://localhost:{port}/api", flush=True)
    print("================================================================", flush=True)
    app = create_app()
    app.run(host="0.0.0.0", port=port, debug=False)
