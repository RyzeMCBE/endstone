// Copyright (c) 2026, The Endstone Project. All Rights Reserved.
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0

#pragma once

#include <cstddef>
#include <mutex>
#include <optional>
#include <string>
#include <string_view>

namespace endstone::core::devtools {

// Each packet type has its own bounded, thread-safe first-frame cache.
template <int Id>
class VanillaPacketCapture {
public:
    static constexpr int PacketId = Id;

    static void capture(std::string_view framed_packet)
    {
        constexpr std::size_t MaxPacketBytes = 64U * 1024U * 1024U;
        if (framed_packet.empty() || framed_packet.size() > MaxPacketBytes) {
            return;
        }
        std::lock_guard lock(mutex());
        if (storedPacket().empty()) {
            storedPacket().assign(framed_packet);
        }
    }

    [[nodiscard]] static bool hasPacket()
    {
        std::lock_guard lock(mutex());
        return !storedPacket().empty();
    }

    [[nodiscard]] static std::optional<std::string> snapshot()
    {
        std::lock_guard lock(mutex());
        if (storedPacket().empty()) {
            return std::nullopt;
        }
        return storedPacket();
    }

private:
    [[nodiscard]] static std::mutex &mutex()
    {
        static std::mutex value;
        return value;
    }

    [[nodiscard]] static std::string &storedPacket()
    {
        static std::string value;
        return value;
    }
};

using JigsawPacketCapture = VanillaPacketCapture<313>;
using CraftingPacketCapture = VanillaPacketCapture<52>;

}  // namespace endstone::core::devtools
