import React, { useEffect, useState } from 'react';
import { Animated, Text, View, StyleSheet, TouchableOpacity } from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useGlobalStore } from '../store/useGlobalStore';

export const PushBanner = () => {
    const { currentNotif, hideNotif } = useGlobalStore();
    const [visible, setVisible] = useState(false);
    const insets = useSafeAreaInsets();
    const translateY = new Animated.Value(-120);

    useEffect(() => {
        if (currentNotif?.visible) {
            setVisible(true);
            Animated.spring(translateY, {
                toValue: 0,
                useNativeDriver: true,
                tension: 20,
                friction: 7,
            }).start();
        } else {
            Animated.timing(translateY, {
                toValue: -120,
                duration: 300,
                useNativeDriver: true,
            }).start(() => setVisible(false));
        }
    }, [currentNotif?.visible]);

    if (!visible || !currentNotif) return null;

    const { tipo, titulo, mensaje } = currentNotif;

    // Configuración según el tipo (basado en main.py)
    const config = {
        fuga:   { icon: 'alert-circle', color: '#ff3d57', bg: '#1a0a0d' },
        info:   { icon: 'checkmark-circle', color: '#00e676', bg: '#0a1a10' },
        accion: { icon: 'construct', color: '#ff9100', bg: '#1a140a' },
        alerta: { icon: 'notifications', color: '#00e5ff', bg: '#0a1a1c' },
    }[tipo] || { icon: 'notifications', color: '#00e5ff', bg: '#0a1a1c' };

    return (
        <Animated.View 
            style={[
                styles.container, 
                { 
                    top: Math.max(insets.top, 20),
                    transform: [{ translateY }] 
                }
            ]}
        >
            <View 
                style={{ backgroundColor: config.bg, borderColor: config.color }}
                className="p-4 rounded-2xl flex-row items-center border-2 shadow-2xl"
            >
                <View style={{ backgroundColor: config.color + '33' }} className="p-2 rounded-full mr-3">
                    <Ionicons name={config.icon as any} size={24} color={config.color} />
                </View>
                <View className="flex-1">
                    <Text style={{ color: config.color }} className="font-black text-sm">{titulo}</Text>
                    <Text className="text-white/80 text-xs">{mensaje}</Text>
                </View>
                <TouchableOpacity 
                    onPress={hideNotif}
                    style={{ backgroundColor: config.color + '33' }}
                    className="px-3 py-1.5 rounded-lg"
                >
                    <Text style={{ color: config.color }} className="font-bold text-xs">OK</Text>
                </TouchableOpacity>
            </View>
        </Animated.View>
    );
};

const styles = StyleSheet.create({
    container: {
        position: 'absolute',
        left: 20,
        right: 20,
        zIndex: 9999,
    },
});
