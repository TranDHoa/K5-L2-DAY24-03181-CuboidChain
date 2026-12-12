#!/usr/bin/env python3
"""List CVAT tasks/jobs without storing credentials."""
from __future__ import annotations

import argparse
import getpass
from cvat_sdk.api_client import ApiClient, Configuration, models


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cvat-url", default="http://localhost:8080")
    parser.add_argument("--cvat-user", required=True)
    args = parser.parse_args()
    password = getpass.getpass("Mật khẩu CVAT: ")
    with ApiClient(Configuration(host=args.cvat_url.rstrip("/"))) as client:
        client.auth_api.create_login(
            models.LoginSerializerExRequest(username=args.cvat_user, password=password),
            _request_timeout=30,
        )
        task_page = client.tasks_api.list(page_size=100, _request_timeout=30)
        tasks = getattr(task_page, "results", task_page)
        print("TASKS")
        for task in tasks:
            task_id = task.get("id")
            name = task.get("name")
            status = task.get("status")
            size = task.get("size")
            print(f"task_id={task_id}\tname={name}\tstatus={status}\tsize={size}")
            try:
                job_page = client.jobs_api.list(task_id=task_id, page_size=100, _request_timeout=30)
                jobs = getattr(job_page, "results", job_page)
            except Exception as exc:  # Keep listing other tasks if one job query fails.
                print(f"  jobs_error={type(exc).__name__}: {exc}")
                continue
            for job in jobs:
                print(
                    "  "
                    f"job_id={job.get('id')}\t"
                    f"type={job.get('type')}\t"
                    f"stage={job.get('stage')}\t"
                    f"state={job.get('state')}\t"
                    f"start={job.get('start_frame')}\t"
                    f"stop={job.get('stop_frame')}"
                )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
