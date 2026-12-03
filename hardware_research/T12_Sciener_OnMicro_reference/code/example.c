/* Schematic-only power-domain partitioning note; not production firmware. */
/* User cell lead 3.0..4.2 V is unverified; SoC candidates cited here list <=3.6 V. */
/* Therefore keep MCU supply on a qualified regulator rail; motor VM is a separate
 * load path sized from the selected motor/driver/cell and must not be inferred here. */
typedef enum { POWER_OFF, MCU_RAIL_OK, MOTOR_ALLOWED, LOW_BATTERY_LOCKOUT } power_state_t;
/* Real implementation must define limits from exact cell/SoC/driver datasheets and tests. */
