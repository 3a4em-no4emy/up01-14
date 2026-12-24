package com.example.up0114

import java.util.TreeMap

/**
 * Собирает куски QR-последовательности с компьютера.
 * Формат кусков:
 *   START;N          — начало, N = число кусков
 *   PIECE;i;текст    — кусок номер i (начиная с 1)
 *   END              — конец
 *
 * Пока какого-то номера нет, statusText() возвращает «Ждём кусок N».
 * Готовность фиксируется только после END, когда все куски 1..N собраны.
 */
class QrTransferManager {

    private var total: Int? = null
    private val pieces = TreeMap<Int, String>()
    private var done = false

    fun reset() {
        total = null
        pieces.clear()
        done = false
    }

    /**
     * Принять один QR.
     * @return true, если именно этот вызов завершил передачу.
     */
    fun feed(raw: String): Boolean {
        if (done) return false
        val text = raw.trim()

        when {
            text.startsWith("START;") -> {
                val n = text.removePrefix("START;").trim().toIntOrNull()
                if (n != null && n > 0 && total == null) {
                    total = n
                    pieces.clear()
                }
                return false
            }

            text.startsWith("PIECE;") -> {
                val n = total ?: return false
                val rest = text.removePrefix("PIECE;")
                val parts = rest.split(";", limit = 2)
                if (parts.size == 2) {
                    val idx = parts[0].trim().toIntOrNull()
                    if (idx != null && idx in 1..n) {
                        pieces[idx] = parts[1]
                    }
                }
                return false
            }

            text == "END" -> {
                val n = total ?: return false
                if (pieces.size == n && (1..n).all { pieces.containsKey(it) }) {
                    done = true
                    return true
                }
                return false
            }
        }
        return false
    }

    fun statusText(): String {
        if (done) return "Готово"
        val n = total ?: return "Ждём начало"
        for (i in 1..n) {
            if (!pieces.containsKey(i)) return "Ждём кусок $i"
        }
        return "Ждём конец"
    }

    fun getPieces(): List<String> {
        val n = total ?: return emptyList()
        val result = mutableListOf<String>()
        for (i in 1..n) {
            result.add(pieces[i] ?: "")
        }
        return result
    }
}