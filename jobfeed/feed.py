"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove duplicate jobs using case-insensitive fields and normalized URLs."""
    from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

    seen_fields = set()
    seen_urls = set()
    out = []

    for j in jobs:
        fields_key = (
            j["company"].strip().casefold(),
            j["title"].strip().casefold(),
            j["city"].strip().casefold()
        )

        raw_url = (j.get("url") or "").strip()
        url_key = ""

        if raw_url:
            parsed = urlsplit(raw_url)

            query_params = [
                (key, value)
                for key, value in parse_qsl(
                    parsed.query, keep_blank_values=True
                )
                if not key.casefold().startswith("utm_")
                and key.casefold() not in {"fbclid", "gclid"}
            ]

            url_key = urlunsplit((
                parsed.scheme.casefold(),
                parsed.netloc.casefold(),
                parsed.path,
                urlencode(sorted(query_params)),
                ""
            ))

        if fields_key in seen_fields or (
            url_key and url_key in seen_urls
        ):
            continue

        seen_fields.add(fields_key)

        if url_key:
            seen_urls.add(url_key)

        out.append(j)

    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """
    Search jobs by city and role.
    fresher jobs.
    sorted by newest first.
    """

    results = []

    for job in fresher_feed(jobs) if fresher_only else dedupe(jobs):

        if city:
            if normalize_city(job["city"]) != normalize_city(city):
                continue

        if role_contains:
            if role_contains.lower() not in job["title"].lower():
                continue

        results.append(job)

    return sorted(
        results,
        key=lambda job: job["posted_on"],
        reverse=True
    )
