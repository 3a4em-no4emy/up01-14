package com.example.up0114

/**
 * Бизнес-логика: ставка и фраза результата.
 * Ставка — единственное место, где живёт 80.
 */
object Calculator {
    const val RATE = 80  // сутки одной палеты

    data class Result(val ok: Boolean, val phrase: String)

    fun calculate(party: String, palletsRaw: String, daysRaw: String): Result {
        val p = palletsRaw.trim()
        val d = daysRaw.trim()

        if (party.isBlank() || p.isEmpty() || d.isEmpty()) {
            return Result(false, "Ввод не принят")
        }

        val pallets = p.toIntOrNull() ?: return Result(false, "Ввод не принят")
        val days = d.toIntOrNull() ?: return Result(false, "Ввод не принят")

        if (pallets <= 0 || days <= 0) {
            return Result(false, "Ввод не принят")
        }

        val total = pallets * days * RATE
        return Result(true, "Хранение начислено: $total")
    }
}