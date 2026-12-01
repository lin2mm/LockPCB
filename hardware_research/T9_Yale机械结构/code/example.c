/* Illustrative task code only; not flashed or production-qualified. */
#include <stdint.h>
typedef enum { ST_IDLE, ST_PREFLIGHT, ST_DRIVE, ST_CLASSIFY, ST_FAULT } lock_state_t;
typedef struct { uint16_t vbat_mV, current_mA; int16_t temp_cC; uint8_t motion; } sample_t;
/* Thresholds intentionally supplied by validated product configuration. */
lock_state_t step(lock_state_t s, sample_t x, uint16_t vmin_mV, uint16_t imax_mA) {
  if (s==ST_PREFLIGHT && x.vbat_mV < vmin_mV) return ST_FAULT;
  if (s==ST_DRIVE && x.current_mA > imax_mA && !x.motion) return ST_CLASSIFY;
  return s;
}
