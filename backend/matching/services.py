import re
from typing import Iterable


def normalize_text(value: str) -> str:
    return re.sub(r'\s+', ' ', (value or '').lower()).strip()


def calculate_match_score(lost_report, found_report) -> float:
    lost_text = ' '.join([
        lost_report.full_name or '',
        lost_report.document_type or '',
        lost_report.last_seen_location or '',
        lost_report.details or '',
    ])
    found_text = ' '.join([
        found_report.finder_name or '',
        found_report.document_type or '',
        found_report.found_location or '',
        found_report.description or '',
    ])

    score = 0.0
    if lost_report.document_type == found_report.document_type:
        score += 0.45
    if lost_report.last_seen_location and found_report.found_location:
        same_location = normalize_text(lost_report.last_seen_location) == normalize_text(found_report.found_location)
        if same_location:
            score += 0.2
        else:
            overlap = set(normalize_text(lost_report.last_seen_location).split()) & set(normalize_text(found_report.found_location).split())
            score += min(0.12, len(overlap) * 0.05)

    shared_tokens = set(normalize_text(lost_text).split()) & set(normalize_text(found_text).split())
    if shared_tokens:
        score += min(0.3, len(shared_tokens) * 0.08)

    name_overlap = 0
    if lost_report.full_name and found_report.description:
        lost_name_tokens = set(normalize_text(lost_report.full_name).split())
        found_desc_tokens = set(normalize_text(found_report.description).split())
        name_overlap = len(lost_name_tokens & found_desc_tokens)
    score += min(0.15, name_overlap * 0.08)

    return max(0.0, min(1.0, round(score, 4)))


def get_matching_results():
    from documents.models import FoundDocumentReport, LostDocumentReport

    results = []
    for lost in LostDocumentReport.objects.all():
        for found in FoundDocumentReport.objects.all():
            score = calculate_match_score(lost, found)
            if score >= 0.4:
                results.append({
                    'lost_report': lost,
                    'found_report': found,
                    'score': score,
                })
    return sorted(results, key=lambda item: item['score'], reverse=True)
