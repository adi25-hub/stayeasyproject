# TODO - Guest-based Price Calculation

## Plan:
- [x] 1. Add `price_per_night` field to Hotel model (hotels/models.py)
- [x] 2. Run migration to add the new field
- [x] 3. Update hotel_detail.html - Add JavaScript for dynamic price calculation
- [x] 4. Update views.py - Calculate total_price using (price_per_night * num_nights * guests)
- [x] 5. Update seed_hotels.py to include price_per_night for existing hotels
- [x] 6. Run migration and seed data

## Status: COMPLETED

All tasks have been implemented:
- Hotel model has `price_per_night` field (DecimalField)
- Migration 0006 adds the price_per_night field
- hotel_detail.html includes JavaScript for real-time price calculation based on check-in, check-out dates, and number of guests
- views.py calculates total_price = price_per_night × num_nights × guests
- seed_hotels.py includes price_per_night for all 20 hotels
- Migrations applied and seed data populated successfully

